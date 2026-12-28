-- KROK 3. Tabela dzienna: instalacje + wydatki po (dzień, kampania). Z niej korzysta dashboard.
CREATE TABLE dziennie AS
WITH i AS (
  SELECT dzien, kanal, kampania, COUNT(*) instalacje, SUM(oceniany) oceniani,
         SUM(oceniany*wraca) wracajacy, SUM(oceniany*konfiguracja) po_konfiguracji
  FROM instalacje GROUP BY dzien, kanal, kampania
)
SELECT i.*, s.cost_pln AS koszt
FROM i LEFT JOIN raw_spend s ON s.day = i.dzien AND s.campaign = i.kampania;

-- KROK 4. Wyniki kampanii i kanałów.
-- koszt wracającego = (koszt / instalacje) / (odsetek wracających wśród ocenianych)
CREATE VIEW kampanie AS
SELECT kanal, kampania, ROUND(SUM(koszt),2) koszt, SUM(instalacje) instalacje,
       SUM(oceniani) oceniani, SUM(wracajacy) wracajacy,
       ROUND(SUM(koszt)/SUM(instalacje),2) koszt_instalacji,
       ROUND(1.0*SUM(wracajacy)/SUM(oceniani),4) odsetek_wracajacych,
       ROUND(SUM(koszt)/SUM(instalacje) / (1.0*SUM(wracajacy)/SUM(oceniani)),2) koszt_wracajacego
FROM dziennie GROUP BY kanal, kampania;

CREATE VIEW kanaly AS
SELECT kanal, ROUND(SUM(koszt),2) koszt, SUM(instalacje) instalacje,
       ROUND(SUM(koszt)/SUM(instalacje),2) koszt_instalacji,
       ROUND(1.0*SUM(wracajacy)/SUM(oceniani),4) odsetek_wracajacych,
       ROUND(SUM(koszt)/SUM(instalacje) / (1.0*SUM(wracajacy)/SUM(oceniani)),2) koszt_wracajacego
FROM dziennie GROUP BY kanal;

CREATE VIEW miesiecznie AS
SELECT substr(dzien,1,7) miesiac, kanal, kampania, ROUND(SUM(koszt),2) koszt, SUM(instalacje) instalacje,
       SUM(oceniani) oceniani, SUM(wracajacy) wracajacy,
       ROUND(SUM(koszt)/SUM(instalacje) / (1.0*SUM(wracajacy)/NULLIF(SUM(oceniani),0)),2) koszt_wracajacego
FROM dziennie GROUP BY 1,2,3;

CREATE VIEW sieci_vs_mmp AS
SELECT z.network kanal, z.n zgloszenia_sieci, i.n instalacje_mmp, ROUND(1.0*z.n/i.n,2) krotnosc
FROM (SELECT network, COUNT(*) n FROM zgloszenia GROUP BY 1) z
JOIN (SELECT kanal, COUNT(*) n FROM instalacje GROUP BY 1) i ON i.kanal = z.network;
