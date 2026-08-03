# VolleyOS — Fase 1

Núcleo funcional sin Docker para planificación y gestión de voleibol.

## Incluido

- Next.js + TypeScript, responsive y PWA.
- FastAPI + SQLAlchemy.
- SQLite por defecto; PostgreSQL mediante `DATABASE_URL`.
- Login real con JWT de acceso y refresh token.
- Roles: admin, director, coach, assistant y player.
- CRUD de clubes, equipos, temporadas y jugadoras.
- Dashboard conectado a la API.
- Scripts de arranque para Windows.

## Requisitos

- Node.js 20.9 o superior.
- Python 3.11 o superior.

## 1. Backend

```bat
cd apps\api
py -3.11 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python -m app.seed
uvicorn app.main:app --reload --port 8000
```

API: http://localhost:8000
Swagger: http://localhost:8000/docs

## 2. Frontend

En otra terminal:

```bat
cd apps\web
copy .env.local.example .env.local
npm install
npm run dev
```

Web: http://localhost:3000

## Usuario inicial

- Email: `admin@volleyos.local`
- Contraseña: `Volley2026!`

## GitHub

```bat
git init
git branch -M main
git add .
git commit -m "VolleyOS Fase 1"
git remote add origin https://github.com/TU_USUARIO/TU_REPO.git
git push -u origin main
```

## Vercel

Configura el Root Directory como `apps/web` y añade:

```text
NEXT_PUBLIC_API_URL=https://URL_PUBLICA_DE_TU_API
```

El backend debe publicarse por separado en Railway, Render, un VPS o un servidor propio.
