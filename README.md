# TaskForge

A simple task-tracking app for small teams. Built with Flask.

## What it does

- Register an account, log in
- Create, list, complete, and delete tasks
- That's it. Intentionally minimal — built this in a weekend.

## Stack

- Python 3.11+
- Flask 3.0
- SQLite (via SQLAlchemy)
- Jinja2 templates + vanilla JS frontend (no build step)

## Running locally

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python app.py
# Open http://localhost:5000
```

## Running tests

```bash
pytest -v
```

## Known issues

I haven't gotten to these yet — this is a weekend project I shipped fast.

- **Empty task titles crash the frontend.** The POST `/api/tasks` endpoint
  accepts tasks with empty or whitespace-only titles. The frontend then
  renders empty rows that look broken. Need input validation on the API
  side. See `app.py` near the `create_task` route — there's a `TODO`.
- Sessions don't expire (works fine for now since it's just me using it).
- No password reset flow yet.

## License

MIT
