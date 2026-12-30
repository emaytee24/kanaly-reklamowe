"""Od surowych CSV do liczb w raporcie. Uruchomienie: python3 analiza.py <folder_z_csv>
Tylko biblioteka standardowa Pythona (3.9+)."""
import csv, math, random, shutil, sqlite3, sys
from collections import defaultdict
from datetime import datetime
from itertools import combinations, combinations_with_replacement
from pathlib import Path
from zoneinfo import ZoneInfo

TU = Path(__file__).resolve().parent
WYNIKI = TU / "wyniki"; WYNIKI.mkdir(exist_ok=True)
DASHBOARD = TU.parent / "evidence" / "sources" / "dane"
PL = ZoneInfo("Europe/Warsaw")

def wczytaj(db, folder):
    liczbowe = {"install_time", "reported_at", "event_time", "cost_pln"}
    for nazwa in ["installs", "ad_network_downloads", "events", "spend"]:
        with open(Path(folder) / f"{nazwa}.csv", encoding="utf-8-sig", newline="") as f:
            r = csv.reader(f); kol = next(r)
            typy = ",".join(f"{k} {'REAL' if k in liczbowe else 'TEXT'}" for k in kol)
            db.execute(f"CREATE TABLE raw_{nazwa} ({typy})")
            db.executemany(f"INSERT INTO raw_{nazwa} VALUES ({','.join('?'*len(kol))})", r)

def zapisz(db, nazwa, sql):
    cur = db.execute(sql)
    with open(WYNIKI / f"{nazwa}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow([d[0] for d in cur.description]); w.writerows(cur)

# ---------- statystyka ----------
def test_dwoch_odsetkow(a, n, b, m):
    """Czy odsetek a/n różni się od b/m? Zwraca różnicę, 95% przedział i p (test z)."""
    p1, p2 = a / n, b / m
    wsp = (a + b) / (n + m)
    z = (p1 - p2) / math.sqrt(wsp * (1 - wsp) * (1 / n + 1 / m))
    se = math.sqrt(p1 * (1 - p1) / n + p2 * (1 - p2) / m)
    d = p1 - p2
    return d, d - 1.96 * se, d + 1.96 * se, math.erfc(abs(z) / math.sqrt(2))

def holm(p):
    """Poprawka na wiele porównań naraz (Holm)."""
    kolej = sorted(range(len(p)), key=p.__getitem__); wynik = [0.0] * len(p); poprz = 0.0
    for i, idx in enumerate(kolej):
        poprz = max(poprz, min(1.0, (len(p) - i) * p[idx])); wynik[idx] = poprz
    return wynik

def testy_par(db, nazwa, grupa, warunek):
    g = db.execute(f"SELECT {grupa}, SUM(wraca), COUNT(*) FROM instalacje "
                   f"WHERE oceniany=1 AND {warunek} GROUP BY 1").fetchall()
    w = [(x[0], y[0], test_dwoch_odsetkow(x[1], x[2], y[1], y[2])) for x, y in combinations(g, 2)]
    popr = holm([t[3] for *_, t in w])
    return [[nazwa, a, b, round(100*t[0], 1), round(100*t[1], 1), round(100*t[2], 1), f"{p:.3g}",
             "tak" if p < 0.05 else "nie"] for (a, b, t), p in zip(w, popr)]

def przedzial_kosztu(db, powtorzen=2000):
    """Bootstrap po dniach: losujemy dni ze zwracaniem i liczymy koszt wracającego od nowa."""
    random.seed(1)
    dni = defaultdict(list)
    for k, *w in db.execute("SELECT kampania, koszt, instalacje, wracajacy, oceniani FROM dziennie "
                            "WHERE koszt IS NOT NULL AND dzien <= '2026-11-23'"):
        dni[k].append(w)
    wynik = []
    for k, v in sorted(dni.items()):
        proby = []
        for _ in range(powtorzen):
            c, i, a, o = map(sum, zip(*random.choices(v, k=len(v))))
            if a: proby.append(c / i / (a / o))
        proby.sort()
        wynik.append([k, len(v), round(proby[int(.025*len(proby))], 2), round(proby[int(.975*len(proby))], 2)])
    return wynik

def elastycznosc(db):
    """Jak rosną instalacje, gdy w danym miesiącu rośnie dzienny budżet (nachylenie log-log)."""
    g = defaultdict(list)
    for k, m, c, i in db.execute("SELECT kampania, substr(dzien,1,7), koszt, instalacje FROM dziennie WHERE koszt>0"):
        g[k, m].append((math.log(c), math.log(i)))
    xy, xx = defaultdict(float), defaultdict(float)
    for (k, _), v in g.items():
        mx = sum(a for a, _ in v) / len(v); my = sum(b for _, b in v) / len(v)
        xy[k] += sum((a-mx)*(b-my) for a, b in v); xx[k] += sum((a-mx)**2 for a, _ in v)
    return {k: xy[k] / xx[k] for k in xx if xx[k]}

def scenariusz(db):
    """Przenosimy budżet dwóch najdroższych kampanii. Przy większym budżecie każda kolejna złotówka
    działa słabiej: wracający = dzisiejsi * (nowy budżet / stary) ** elastyczność."""
    k = {r[0]: (r[1], r[2]) for r in db.execute("SELECT kampania, koszt, koszt_wracajacego FROM kampanie WHERE koszt>0")}
    el = elastycznosc(db)
    slabe = ["TT_AND_Spark", "META_AND_Advantage"]
    budzet = sum(k[s][0] for s in slabe)
    tracimy = sum(k[s][0] / k[s][1] for s in slabe)
    razem = sum(c / a for c, a in k.values())
    cele = ["GOOG_AND_UAC_Installs", "GOOG_AND_UAC_tCPA", "META_IOS_Advantage", "META_IOS_Broad"]

    def zysk(cel, kwota):
        c, a = k[cel]
        return c / a * ((1 + kwota / c) ** el[cel] - 1)

    wynik = []
    for cel in cele:
        netto = zysk(cel, budzet) - tracimy
        wynik.append([cel, round(budzet), round(el[cel], 2), round(100 * budzet / k[cel][0]), round(netto),
                      round(100 * netto / razem, 1)])
    netto = sum(zysk(cel, budzet / len(cele)) for cel in cele) - tracimy
    wynik.append(["po_rowno", round(budzet), "", "", round(netto), round(100 * netto / razem, 1)])
    return wynik

def plan(db):
    """Cztery ćwiartki przenoszonych pieniędzy: sprawdzamy wszystkie układy, w których połowa zostaje
    na Androidzie, a połowa idzie na iPhona, i bierzemy ten z największą liczbą wracających."""
    k = {r[0]: (r[1], r[2]) for r in db.execute("SELECT kampania, koszt, koszt_wracajacego FROM kampanie WHERE koszt>0")}
    el = elastycznosc(db)
    slabe = ["TT_AND_Spark", "META_AND_Advantage"]
    budzet = sum(k[s][0] for s in slabe)
    tracimy = sum(k[s][0] / k[s][1] for s in slabe)
    razem = sum(c / a for c, a in k.values())
    cele = ["GOOG_AND_UAC_Installs", "GOOG_AND_UAC_tCPA", "META_IOS_Advantage", "META_IOS_Broad"]

    def netto(uklad):
        return sum(k[c][0] / k[c][1] * ((1 + budzet * uklad.count(c) / 4 / k[c][0]) ** el[c] - 1)
                   for c in set(uklad)) - tracimy

    pol_na_pol = [u for u in combinations_with_replacement(cele, 4) if sum(c.startswith("GOOG") for c in u) == 2]
    uklad = max(pol_na_pol, key=netto)
    return [[c, uklad.count(c), round(budzet * uklad.count(c) / 4), round(100 * budzet * uklad.count(c) / 4 / k[c][0]),
             round(netto(uklad)), round(100 * netto(uklad) / razem, 1)] for c in cele if c in uklad]

def symulator(db):
    """Dane do klikanego symulatora w dashboardzie (ten sam wzór co w scenariusz i plan)."""
    k = {r[0]: (r[1], r[2]) for r in db.execute("SELECT kampania, koszt, koszt_wracajacego FROM kampanie WHERE koszt>0")}
    el = elastycznosc(db)
    slabe = ["TT_AND_Spark", "META_AND_Advantage"]
    cele = ["GOOG_AND_UAC_Installs", "GOOG_AND_UAC_tCPA", "META_IOS_Advantage", "META_IOS_Broad"]
    return [[c, "zrodlo" if c in slabe else "cel", k[c][0], k[c][0] / k[c][1], el[c],
             sum(a / b for a, b in k.values())] for c in slabe + cele]

def przedzial_kanalow(db, powtorzen=2000):
    """Czy kanały różnią się CENĄ wracającego (nie tylko odsetkiem)? Bootstrap po dniach,
    te same wylosowane dni dla wszystkich kanałów, więc można odejmować ceny od siebie."""
    random.seed(1)
    dni = defaultdict(dict)
    for k, d, *w in db.execute("SELECT kanal, dzien, SUM(koszt), SUM(instalacje), SUM(wracajacy), SUM(oceniani) "
                               "FROM dziennie WHERE koszt IS NOT NULL AND kanal<>'Samsung Ads' "
                               "AND dzien <= '2026-11-23' GROUP BY 1, 2"):
        dni[d][k] = w
    daty, ceny = sorted(dni), defaultdict(list)
    for _ in range(powtorzen):
        suma = defaultdict(lambda: [0, 0, 0, 0])
        for d in random.choices(daty, k=len(daty)):
            for k, w in dni[d].items():
                suma[k] = [x + y for x, y in zip(suma[k], w)]
        for k, (c, i, a, o) in suma.items():
            ceny[k].append(c / i / (a / o))
    ceny["Google Ads minus Meta Ads"] = [g - m for g, m in zip(ceny["Google Ads"], ceny["Meta Ads"])]
    wynik = []
    for k, v in ceny.items():
        v = sorted(v)
        wynik.append([k, round(v[int(.025 * len(v))], 2), round(v[int(.975 * len(v))], 2)])
    return wynik

def tabela(nazwa, naglowek, wiersze):
    with open(WYNIKI / f"{nazwa}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(naglowek); w.writerows(wiersze)

def main():
    baza = TU / "dane.db"; baza.unlink(missing_ok=True)
    db = sqlite3.connect(baza)
    db.create_function("dzien_pl", 1, lambda t: datetime.fromtimestamp(t, PL).date().isoformat(), deterministic=True)
    wczytaj(db, sys.argv[1])
    for plik in sorted((TU / "sql").glob("*.sql")):
        db.executescript(plik.read_text(encoding="utf-8"))
    db.commit()

    jedna = lambda s: db.execute(s).fetchone()[0]
    kontrola = [
        ["zdarzenia surowe", jedna("SELECT COUNT(*) FROM raw_events")],
        ["w tym bez identyfikatora", jedna("SELECT COUNT(*) FROM raw_events WHERE user_ref=''")],
        ["zdarzenia po czyszczeniu", jedna("SELECT COUNT(*) FROM zdarzenia")],
        ["zgloszenia sieci usuniete jako kopie", jedna("SELECT (SELECT COUNT(*) FROM raw_ad_network_downloads)-(SELECT COUNT(*) FROM zgloszenia)")],
        ["instalacje", jedna("SELECT COUNT(*) FROM instalacje")],
        ["instalacje oceniane pod katem powrotu", jedna("SELECT SUM(oceniany) FROM instalacje")],
        ["wydatki w zrodle PLN", round(jedna("SELECT SUM(cost_pln) FROM raw_spend"), 2)],
        ["wydatki po polaczeniu PLN", round(jedna("SELECT SUM(koszt) FROM dziennie"), 2)],
    ]
    # zabezpieczenia: łączenie niczego nie może zgubić ani zdublować
    assert jedna("SELECT COUNT(*) FROM instalacje") == jedna("SELECT COUNT(*) FROM raw_installs")
    assert abs(kontrola[-1][1] - kontrola[-2][1]) < 0.01, "część wydatków nie znalazła instalacji"
    tabela("0_kontrola", ["co", "ile"], kontrola)

    for n, s in [("1_kanaly", "SELECT * FROM kanaly ORDER BY koszt_wracajacego"),
                 ("2_kampanie", "SELECT * FROM kampanie ORDER BY koszt_wracajacego"),
                 ("3_miesiecznie", "SELECT * FROM miesiecznie ORDER BY 1,2,3"),
                 ("4_dashboard_dziennie", "SELECT d.*, CASE WHEN d.dzien>'2026-11-23' THEN 'niepelne' ELSE 'pelne' END dane_7dni FROM dziennie d ORDER BY dzien, kampania"),
                 ("5_sieci_vs_mmp", "SELECT * FROM sieci_vs_mmp ORDER BY krotnosc DESC")]:
        zapisz(db, n, s)

    platne = "kanal NOT IN ('Organic','Samsung Ads')"   # Samsung: 16 instalacji, za mało
    testy = (testy_par(db, "kanały, cały rok", "kanal", platne)
             + testy_par(db, "kanały, ten sam okres 06-11", "kanal", platne + " AND dzien>='2026-06-01'")
             + testy_par(db, "kanały, tylko Android", "kanal", platne + " AND system='Android'")
             + testy_par(db, "kanały, tylko iOS", "kanal", platne + " AND system='iOS'")
             + testy_par(db, "kampanie", "kampania", platne))
    tabela("6_testy", ["porownanie", "A", "B", "roznica_pp", "od", "do", "p_po_poprawce", "istotne"], testy)
    tabela("7_koszt_przedzial", ["kampania", "dni", "od", "do"], przedzial_kosztu(db))
    tabela("8_scenariusz", ["dokad", "przenoszone_PLN", "elastycznosc", "wzrost_budzetu_proc", "dodatkowi_netto", "proc_wiecej"], scenariusz(db))
    tabela("12_plan", ["kampania", "cwiartki", "kwota_PLN", "wzrost_budzetu_proc", "dodatkowi_netto", "proc_wiecej"], plan(db))
    tabela("13_symulator", ["kampania", "rola", "koszt", "wracajacy", "elastycznosc", "wracajacy_wszyscy"], symulator(db))

    # sprawdzenie, czy wnioski nie zależą od przyjętej definicji wartościowego użytkownika
    zapisz(db, "9_inne_definicje", """SELECT kampania, ROUND(AVG(wraca),3) wraca, ROUND(AVG(konfiguracja),3) konfiguracja
        FROM instalacje WHERE oceniany=1 AND kampania<>'' GROUP BY 1 ORDER BY 2 DESC""")
    tabela("11_kanaly_przedzial", ["kanal", "od", "do"], przedzial_kanalow(db))
    zapisz(db, "10_dane_dashboardu", "SELECT * FROM dane_dashboardu ORDER BY data, kampania, telefon")
    for kol, zrodlo in [("koszt", "SELECT SUM(cost_pln) FROM raw_spend"), ("pobrania", "SELECT COUNT(*) FROM raw_installs")]:
        assert abs(jedna(f"SELECT SUM({kol}) FROM dane_dashboardu") - jedna(zrodlo)) < 0.01, f"dashboard: nie zgadza sie {kol}"
    # dashboard czyta dokładnie te pliki, więc jedno uruchomienie odświeża też jego dane
    for zrodlo, cel in [("10_dane_dashboardu", "dzienne"), ("6_testy", "testy"), ("8_scenariusz", "scenariusz"), ("12_plan", "plan"), ("13_symulator", "symulator"),
                        ("5_sieci_vs_mmp", "sieci"), ("7_koszt_przedzial", "przedzial"),
                        ("11_kanaly_przedzial", "przedzial_kanaly")]:
        if DASHBOARD.is_dir():  # w paczce z samym kodem dashboardu nie ma
            shutil.copyfile(WYNIKI / f"{zrodlo}.csv", DASHBOARD / f"{cel}.csv")
    print("Gotowe. Wyniki w", WYNIKI)

if __name__ == "__main__":
    main()
