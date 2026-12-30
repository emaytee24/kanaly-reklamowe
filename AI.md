# Jak korzystałem z AI

Pracowałem z Claude (Claude Code). Kod, dashboard i pierwsze wersje tekstów napisało AI. Ja nadawałem kierunek,
dopytywałem o pojęcia i założenia i decydowałem, co zostaje.

**Co zrobiło AI**
- czyszczenie i łączenie danych (SQL), testy, przedziały i symulacja (Python),
- przegląd danych pod kątem błędów (kopie zdarzeń, pusty identyfikator, czas UTC),
- propozycja definicji „wracającego użytkownika” i tekst rekomendacji,
- dashboard (Evidence: SQL + Markdown, własne komponenty wykresów).

**Co było po mojej stronie**
- wymóg prostego języka: ma to zrozumieć dyrektor marketingu, nie analityk,
- wybór narzędzia (zacząłem od Looker Studio, skończyłem na Evidence, bo dawał lepszy wygląd i link bez logowania),
- kierunek graficzny (inspiracje: Paula Scher, Christoph Niemann) i wiele rund poprawek czytelności,
- pytania o to, skąd biorą się liczby, czy plan przesuwania budżetu jest bezpieczny i czy dyrektor może sam
  sprawdzić inne podziały (stąd symulator).

**Na co trzeba było uważać**
AI też się myliło. Przykład: w jednej wersji napisało, że cena wracającego w ciągu roku „się nie pogorszyła”,
a wzrosła o 11%. Pierwszy próg bezpieczeństwa w planie (13 zł) był zbyt luźny i został obniżony do 11,50 zł.
Dlatego twierdzenia w tekstach sprawdzaliśmy jeszcze raz na danych.

**Jak sprawdzić liczby**
Kod uruchamia się od surowych plików i sam kontroluje, że łączenie nie gubi instalacji ani wydatków.
Dashboard czyta pliki wyliczone przez `analiza.py`.
