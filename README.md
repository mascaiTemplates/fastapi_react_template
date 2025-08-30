## Setup

Backend (FastAPI):

1. Create venv and install deps
   - `python3 -m venv .venv && source .venv/bin/activate`
   - `pip install -r requirements.txt` (or install listed packages manually)

2. Configure Postgres
   - Ensure Docker Desktop is running
   - `docker compose up -d`

3. Run migrations
   - `alembic revision --autogenerate -m "init"`
   - `alembic upgrade head`

4. Run API
   - `uvicorn backend.app.main:app --reload --port 8000`

Frontend (React + Vite):

1. Install deps
   - `cd frontend && npm install`
2. Dev server
   - `npm run dev`

Environment:

- Frontend can configure API base via `VITE_API_BASE` env var; default is `http://localhost:8000`.
- Backend DB defaults (in code) are `postgres/postgres@appdb` on `localhost:5432`. Adjust in `backend/app/core/config.py` or provide env vars.


