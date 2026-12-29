# Marketplace

Aplicatie web cu interfata in romana si engleza. Pagina principala verifica legatura dintre Next.js, FastAPI si PostgreSQL si afiseaza un exemplu de pret in RON. Limba si tema se pastreaza dupa reincarcare.

## Pornire locala

Ai nevoie de Python 3.11, Node.js 24 cu npm si o baza PostgreSQL dedicata aplicatiei. Comenzile de mai jos folosesc PowerShell. Deschide doua terminale in radacina proiectului.

### Configurarea bazei de date

Creeaza o baza goala si un utilizator care poate aplica migrari in acea baza. Configureaza conexiunea prin variabile de mediu in terminalul API-ului sau printr-un fisier local `.env` in radacina proiectului.

| Variabila | Valoare |
| --- | --- |
| `POSTGRES_HOST` | Adresa serverului PostgreSQL. Implicit `127.0.0.1` |
| `POSTGRES_PORT` | Portul serverului. Implicit `5432` |
| `POSTGRES_DB` | Numele bazei de date |
| `POSTGRES_USER` | Utilizatorul PostgreSQL |
| `POSTGRES_PASSWORD` | Parola locala a utilizatorului, obligatorie |

Pastreaza parolele local. Variabilele cu prefixul `NEXT_PUBLIC_` sunt vizibile in browser.

### API

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m alembic upgrade head
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

### Interfata

In al doilea terminal, porneste serverul Next.js.

```powershell
cd frontend
npm.cmd ci
npm.cmd run dev -- --hostname 127.0.0.1
```

Deschide [aplicatia](http://127.0.0.1:3000). [GET /api/health](http://127.0.0.1:3000/api/health) raspunde cu `200` si `{"status":"ok"}` dupa o interogare SQL reusita. O baza de date indisponibila produce `503` si `{"code":"SERVICE_UNAVAILABLE"}`.

Opreste serverele cu Ctrl+C in fiecare terminal.

## Teste

Ruleaza `.\.venv\Scripts\python.exe -m pytest -q` din `backend`. Din `frontend` ruleaza `npm.cmd test`, `npm.cmd run typecheck` si `npm.cmd run build`.
