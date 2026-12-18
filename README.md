# Task API

A Task Manager REST API (FastAPI) that I'm building step by step while learning
real-world Python project structure, coming from Java / Spring Boot.

- **Where I am and what's next:** [PROGRESS.md](PROGRESS.md)
- **Instructions for Claude (tutoring mode):** [CLAUDE.md](CLAUDE.md)

## Setup on a new machine

Windows:
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1        # Command Prompt: .venv\Scripts\activate.bat
pip install -e ".[dev]"
uvicorn task_api.main:app --reload
```

macOS (use `python3`; install it with `brew install python@3.12` if missing):
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
uvicorn task_api.main:app --reload
```

Then open http://127.0.0.1:8000/docs