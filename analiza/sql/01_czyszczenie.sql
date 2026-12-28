-- KROK 1. Czyszczenie. Surowe tabele (raw_*) zostają nietknięte.

-- Zdarzenia: usuwamy identyczne kopie i wiersze bez identyfikatora urządzenia
-- (nie da się ich przypisać do żadnej instalacji).
CREATE TABLE zdarzenia AS
SELECT DISTINCT user_ref, event_time, event_name, system, app_version
FROM raw_events WHERE user_ref <> '';
CREATE INDEX ix_zd ON zdarzenia(user_ref);

-- Zgłoszenia sieci reklamowych: usuwamy identyczne kopie.
CREATE TABLE zgloszenia AS SELECT DISTINCT * FROM raw_ad_network_downloads;
CREATE INDEX ix_zg ON zgloszenia(advertising_id);

-- KROK 2. Łączenie: jeden wiersz = jedna instalacja wg MMP.
-- device_key '000000' jest wspólny dla wielu instalacji, więc nie łączymy po nim
-- (instalacja zostaje w liczniku i w koszcie, ale nie oceniamy jej jakości).
CREATE TABLE instalacje AS
SELECT i.install_id,
       i.channel AS kanal,
       i.campaign AS kampania,
       i.ad_id,
       dzien_pl(i.install_time) AS dzien,
       MAX(z.system) AS system,
       -- "wracający": wyszukał coś lub otworzył treść po pierwszej dobie, do 7. dnia
       MAX(CASE WHEN z.event_name IN ('content_view','search_completed')
                 AND z.event_time - i.install_time BETWEEN 86400 AND 604800
                THEN 1 ELSE 0 END) AS wraca,
       MAX(CASE WHEN z.event_name = 'onboarding_finished' THEN 1 ELSE 0 END) AS konfiguracja,
       -- czy da się go uczciwie ocenić: znany identyfikator i pełne 7 dni obserwacji
       CASE WHEN i.device_key <> '000000' AND dzien_pl(i.install_time) <= '2026-11-23'
            THEN 1 ELSE 0 END AS oceniany
FROM raw_installs i
LEFT JOIN zdarzenia z ON z.user_ref = i.device_key AND i.device_key <> '000000'
GROUP BY i.install_id;
CREATE INDEX ix_in ON instalacje(dzien, kampania);
