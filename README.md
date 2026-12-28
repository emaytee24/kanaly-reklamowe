# Kanały reklamowe: cena wracającego użytkownika

Dashboard w [Evidence](https://evidence.dev) (SQL + Markdown): https://emaytee24.github.io/kanaly-reklamowe/

- `analiza/` – kod od plików CSV do liczb (Python + SQL): `python3 analiza/analiza.py "<folder z CSV>"`
- `evidence/` – dashboard. Zawiera tylko dane zagregowane; surowych danych w repozytorium nie ma.

Uruchomienie lokalne (Node 22+):

    cd evidence && npm ci && npm run sources && npm run dev
