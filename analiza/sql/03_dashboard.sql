-- KROK 5. Jedna płaska tabela pod dashboard: dzień × kampania × telefon.
-- Kolumny *_platne są zerem dla ruchu organicznego, żeby nie zaniżał cen.
CREATE TABLE nazwy (kampania TEXT PRIMARY KEY, nazwa TEXT);
INSERT INTO nazwy VALUES
 ('META_IOS_Advantage','Meta, iPhone „Advantage”'), ('META_IOS_Broad','Meta, iPhone „szeroka”'),
 ('META_IOS_Lookalike','Meta, iPhone „podobni”'), ('META_AND_Advantage','Meta, Android „Advantage”'),
 ('META_AND_Broad','Meta, Android „szeroka”'), ('GOOG_AND_UAC_Installs','Google, Android (instalacje)'),
 ('GOOG_AND_UAC_tCPA','Google, Android (koszt docelowy)'), ('GOOG_IOS_UAC_Installs','Google, iPhone'),
 ('ASA_IOS_Brand','Apple, nasza marka'), ('ASA_IOS_Generic','Apple, hasła ogólne'),
 ('TT_AND_Spark','TikTok, Android'), ('TT_IOS_Spark','TikTok, iPhone'), ('SAM_AND_Test','Samsung, test'), ('','Bez reklamy');

CREATE VIEW dane_dashboardu AS
WITH i AS (
  SELECT dzien, kanal, kampania,
         CASE WHEN system IS NOT NULL THEN system
              WHEN kampania LIKE '%\_IOS\_%' ESCAPE '\' THEN 'iOS'
              WHEN kampania LIKE '%\_AND\_%' ESCAPE '\' THEN 'Android' ELSE 'nieznany' END AS telefon,
         COUNT(*) pobrania, SUM(oceniany) oceniani, SUM(oceniany*wraca) wracajacy,
         SUM(oceniany*konfiguracja) po_konfiguracji
  FROM instalacje GROUP BY 1,2,3,4
)
SELECT i.dzien AS data, i.kanal, n.nazwa AS kampania, i.telefon,
       COALESCE(s.cost_pln,0) AS koszt, i.pobrania, i.oceniani, i.wracajacy, i.po_konfiguracji,
       CASE WHEN i.kanal<>'Organic' THEN i.pobrania ELSE 0 END AS pobrania_platne,
       CASE WHEN i.kanal<>'Organic' THEN i.oceniani ELSE 0 END AS oceniani_platne,
       CASE WHEN i.kanal<>'Organic' THEN i.wracajacy ELSE 0 END AS wracajacy_platne
FROM i JOIN nazwy n USING (kampania)
LEFT JOIN raw_spend s ON s.day=i.dzien AND s.campaign=i.kampania;
