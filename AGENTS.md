# Project guidance

This is a local Django teaching project. Preserve the examples of JSON, regex validation, SQLite, NumPy, pandas, Matplotlib and Seaborn when making changes.

## Fresh checkout

- Install uv, then run `uv sync --locked` (uv can install the Python version from `.python-version`).
- Run `uv run python manage.py migrate` to create and initialize the local `db.sqlite3`; no separate SQLite server is required.
- Start locally with `uv run python manage.py runserver`. Import `data/sample_records.json` through the dashboard if sample records are desired. Importing it twice fails on duplicate IDs.
- Run `uv run python manage.py check` and `uv run python manage.py test` after changes.

## Changes and data

- Use `uv add` for third-party dependencies and commit `pyproject.toml` and `uv.lock` together. `json`, `re`, and `sqlite3` are part of Python.
- Commit Django migrations for model changes. After pulling, run `uv sync --locked` and `uv run python manage.py migrate`.
- Do not commit `.venv`, `db.sqlite3`, secrets, or user exports. Do not delete an existing database without the owner's explicit request; it contains local data.
- The included settings and server are for local development. Do not deploy them unchanged.
