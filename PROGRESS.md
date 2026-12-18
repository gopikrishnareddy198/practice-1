# Task API: learning progress

Goal: learn real-world Python project structure in 1 week by building a Task Manager REST API
(FastAPI + SQLAlchemy), step by step.

## ▶ Current position (update at the end of every session)
- **Day 1, about to start Step 2** (settings from `.env`). Step 2 instructions were given but no
  Step 2 code exists yet (no `core/` folder, no `.env`).
- **Fix first** (found in review, user should fix these themselves):
  1. `main.py`: `hello` still has `name: int` (from the experiment) → change back to `name: str`,
     and return `{"message": f"Hello, {name}!"}` instead of a plain string.
  2. `pyproject.toml`: `[tools.setuptools.packages.find]` is a typo → must be `[tool.setuptools...]`
     (singular). setuptools ignores the misspelled section; it only works now because of auto-discovery.
- Then do Step 2 checkpoint questions: does editing `.env` change `/docs` with `--reload`?
  Which wins, an env var or `.env`?

## 7-day plan

### Day 1: Setup
- [x] Step 1: venv, `pyproject.toml`, `src/` package, first endpoint, `uvicorn` explained
- [x] Finish Step 1 leftovers: `/health` returns `UP`, added `GET /hello/{name}`, did the `name: int` experiment (got 422)
  - To fix: switch back to `name: str` and return a dict `{"message": ...}` instead of a plain string
- [ ] Step 2: settings from `.env` → `core/config.py` (pydantic-settings)

### Day 2: API and DTOs
- [ ] Step 3: Task endpoints with in-memory storage (CRUD) + Pydantic schemas → `schemas/`
- [ ] Python topics: type hints, dataclasses vs Pydantic, list/dict comprehensions

### Day 3: Database
- [ ] Step 4: SQLAlchemy engine/session → `db/`, entity → `models/`, replace in-memory list

### Day 4: Layers and DI
- [ ] Step 5: split into `repositories/`, `services/`, `api/routes/`, `api/deps.py`
- [ ] Step 6: custom exceptions + global error handlers (404 / 409)

### Day 5: Testing
- [ ] Step 7: pytest, fixtures (`conftest.py`), unit tests with a fake repo, integration tests with TestClient

### Day 6: Production essentials
- [ ] Alembic migrations (≈ Flyway)
- [ ] Logging, ruff lint/format
- [ ] async endpoints: when and why

### Day 7: Ship it
- [ ] Git repo + `.gitignore`
- [ ] Dockerfile
- [ ] Review: compare with `../library-api`, add one more resource alone

## Session log
- **2026-12-16**: Created project skeleton, venv, installed with `pip install -e ".[dev]"`,
  app runs with uvicorn. Learned: venv vs Maven, src layout, what uvicorn/ASGI is (≈ embedded Tomcat).
  Learned: Python type hints aren't checked at runtime, but FastAPI uses them for validation (422), f-strings.
- **2026-12-17**: Put the project under git and on GitHub. Added `.gitignore`, `README.md`.
