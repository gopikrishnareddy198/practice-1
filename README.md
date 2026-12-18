# Task API

A Task Manager REST API (FastAPI) that I'm building step by step while learning
real-world Python project structure, coming from Java / Spring Boot.

- **Where I am and what's next:** [PROGRESS.md](PROGRESS.md)
- **Instructions for Claude (tutoring mode):** [CLAUDE.md](CLAUDE.md)

## Setup on a new machine (Windows)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1        # Command Prompt: .venv\Scripts\activate.bat
pip install -e ".[dev]"
uvicorn task_api.main:app --reload  # then open http://127.0.0.1:8000/docs
```
