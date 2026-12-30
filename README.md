# Kanały reklamowe: cena wracającego użytkownika

**Dashboard:** https://emaytee24.github.io/kanaly-reklamowe/ (otwiera się bez logowania)

## Co tu jest
| Element | Gdzie |
|---|---|
| Kod: od CSV do liczb (Python + SQL) | `analiza/` |
| Dashboard (Evidence: SQL + Markdown) | `evidence/` |
| Jak korzystałem z AI | `AI.md` |
| Rekomendacje (1 strona) | `Rekomendacje.pdf` w załączniku maila |

## Jak odtworzyć
    python3 analiza/analiza.py "<folder z CSV>"     # Python 3.9+, bez dodatkowych bibliotek
    cd evidence && npm ci && npm run sources && npm run dev     # Node 22+

Pierwsze polecenie liczy wszystko i samo zapisuje dane dla dashboardu w `evidence/sources/dane/`
(tylko zagregowane; surowych danych w repozytorium nie ma). Teksty wniosków są pisane ręcznie.

## Tok rozumowania
1. MMP (installs.csv) liczy każdą instalację raz, więc to podstawa kosztów. Zgłoszenia sieci służą tylko do porównania.
2. Sama cena instalacji myli, więc główną miarą jest cena wracającego użytkownika.
3. Wynik kanału zależy od telefonu (Meta: dobra na iOS, słaba na Androidzie), więc decyzje dotyczą kampanii.

## Co znaleziono w danych
| Problem | Skala | Obsługa |
|---|---|---|
| Kopie zdarzeń | 29 602 (z identyfikatorem) | usunięte |
| Zdarzenia bez user_ref | 5 276 | pominięte |
| Kopie zgłoszeń sieci | 56 | usunięte |
| Wspólny device_key 000000 | 187 instalacji | w kosztach, bez oceny jakości |
| Niepełne 7 dni | instalacje od 24.11 | bez oceny powrotu |
| Spadek ukończeń onboardingu | Android, 10–23.08 | opisany; miara powrotu go nie używa |
| Czas UTC a wydatki w dniach polskich | wszystkie instalacje | przeliczone |

## Definicje i założenia
- Wracający: search_completed lub content_view między 24 h a 7 dniami po instalacji (definicja własna).
- Cena wracającego: (koszt / instalacje) / odsetek wracających.
- Reguł atrybucji MMP nie znamy.
- Testy: test z dla dwóch odsetków, poprawka Holma. Przedziały ceny (kampanie i kanały): bootstrap po dniach.
- Plan ok. 11%: z układów czterech ćwiartek (połowa na Androidzie, połowa na iPhonie) bierzemy najlepszy w symulacji (`plan` w analiza.py). Warianty z jedną kampanią (7–13%) są w `8_scenariusz`. Przenosimy 102 tys. zł, wracający rosną jak (nowy budżet / stary) ^ elastyczność.
  Elastyczność pochodzi z dziennych wahań budżetu, a w wariantach z jedną kampanią budżety rosną o 80–130% (w planie o 28–67%), więc to orientacja, nie prognoza.
- Progi decyzji (poniżej 10 zł dołóż, powyżej 20 zł ogranicz) i hamulec 11,50 zł w planie: nasza propozycja.
