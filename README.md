# Distributed Job Scheduler

A backend system for submitting, scheduling, executing, monitoring, and managing background jobs across multiple worker processes.

## Tech Stack
- **API**: Python 3.12, FastAPI
- **Database**: PostgreSQL 16, SQLAlchemy 2.0, Alembic
- **Queue / Coordination**: Redis 7
- **Testing**: Pytest
- **Containerization**: Docker Compose

## Quick Start

### 1. Local virtual environment
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

### 2. Start services with Docker Compose
```powershell
docker compose up -d --build
```

The API will be available at `http://localhost:8000` (interactive docs at `http://localhost:8000/docs`).

### 3. Run API locally (with Postgres & Redis running in Docker)
```powershell
docker compose up -d postgres redis
uvicorn app.main:app --reload
```

### 4. Alembic migrations
```powershell
alembic revision --autogenerate -m "create initial tables"
alembic upgrade head
```

### 5. Run tests
```powershell
pytest
```

## Project Structure
```text
app/
  api/          # FastAPI routes
  core/         # Configuration & shared utilities
  db/           # SQLAlchemy engine, session, declarative Base
  models/       # ORM models
  schemas/      # Pydantic request/response schemas
  services/     # Scheduler, queue, lock, retry, recovery logic
  workers/      # Background worker processes
alembic/        # Database migrations
tests/          # Unit and integration tests
```
