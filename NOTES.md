# Learning Notes — API Contract Analyzer

## Day 1 (2026-12-25): Python + FastAPI basics

### Commands
- `uv init <name>` — create new Python project
- `code .` — open current folder in VS Code
- `uv run <file.py>` — run a Python file in the project environment
- `uv add fastapi uvicorn` — install libraries (recorded in pyproject.toml)
- `uv add --dev pytest` — install test framework (dev-only)
- `uv run uvicorn main:app --reload` — start web server, auto-restart on changes (dev only)
- `uv run pytest -v` — run all tests, verbose

### Concepts
- dict = key-value pairs, like Java HashMap / Go map. JSON looks the same.
- Dict comprehension = one-line loop that builds a dict.
- FastAPI = Python web framework; Uvicorn = the server that runs it.
- Endpoint = URL path + HTTP method, e.g. POST /diff.
- Pydantic BaseModel = declarative validation; bad request = automatic 422.
- Decorator @app.post("/diff") registers the handler, like @PostMapping in Spring.