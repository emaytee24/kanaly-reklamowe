# Jak korzystałem z AI

Pracowałem z Claude (Claude Code). Prowadziłem projekt: stawiałem pytania, wybierałem kierunek i odsyłałem do
poprawki to, co nie przekonywało. AI było moim wykonawcą: pisało kod i pierwsze wersje tekstów.

**Mój wkład**
- Na starcie ustawiłem priorytety: co chce zobaczyć zarząd, jakie pułapki mogą siedzieć w danych (kazałem je
  dokładnie przekopać) i jak udostępnić wynik bez problemów technicznych.
- Pilnowałem, żeby wszystko rozumiał dyrektor marketingu, a nie tylko analityk. Zdania i wykresy, których nie dało
  się odczytać od razu, wracały do przeróbki.
- Podważałem wnioski: skąd bierze się szacunek zysku, co znaczy 95% przedziału, czy plan nie skończy się złą
  rekomendacją, czy podział ryzyka da się ująć jak portfel Markowitza.
- Zaproponowałem, żeby dyrektor mógł sam poklikać i sprawdzić inne podziały budżetu. Z tego powstał symulator.
- Zmieniłem narzędzie, gdy wynik w Looker Studio wyglądał słabo, i wyznaczyłem kierunek graficzny
  (inspiracje: Paula Scher, Christoph Niemann).

**Praca AI**
- czyszczenie i łączenie danych (SQL), testy, przedziały i symulacja (Python),
- przegląd danych, propozycja definicji „wracającego użytkownika”, teksty,
- dashboard (Evidence: SQL + Markdown, własne komponenty wykresów).

**Jak sprawdzić liczby**
Kod uruchamia się od surowych plików i sam kontroluje, że łączenie nie gubi instalacji ani wydatków.
Dashboard czyta pliki wyliczone przez `analiza.py`.
