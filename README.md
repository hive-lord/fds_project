# Student Insights — Foundations of Data Science

I built this small Django application for my Foundations of Data Science class. It stores and explores student performance records. Add, edit and delete records, import or export JSON, and view a scatter plot and summary statistics. The included sample data is fictional.

## Setup on a new machine

1. Install [uv](https://docs.astral.sh/uv/getting-started/installation/) and Git. Restart your terminal if `uv` is not found.
2. Clone the repository and start the app with these commands.

   ```sh
   git clone https://github.com/hive-lord/fds_project.git
   cd fds_project
   uv sync --locked
   uv run python manage.py migrate
   uv run python manage.py runserver
   ```

3. Open <http://127.0.0.1:8000/> on that machine. Use **Import JSON** and select `data/sample_records.json`, or add your own records. Stop the server with Ctrl+C.

These commands work in macOS/Linux terminals and Windows PowerShell. `uv sync --locked` uses the committed lockfile and can download Python 3.12 automatically. Python's SQLite support is used by Django; no separate SQLite server or database installation is normally needed. `migrate` creates `db.sqlite3` in the project directory on the target machine. It is intentionally not tracked by Git. To inspect it with an installed SQLite CLI, run `sqlite3 db.sqlite3`; the CLI is optional.

After pulling updates, run `uv sync --locked` and `uv run python manage.py migrate` again. These commands preserve existing records. Back up `db.sqlite3` before deleting it; deleting it removes local data. For a new empty database, stop the server, remove `db.sqlite3`, and run migrations again.

## Using the project

Each record has a unique ID, name, subject, weekly study hours (0–168), score (0–100), and date. IDs accept letters, numbers, underscores and hyphens through a regular expression. JSON import accepts an array with exactly the fields shown in the sample. Imports are atomic: duplicate IDs or invalid fields reject the whole file. Export downloads the current records in the same format. Keep exports safe if they contain real information.

The dashboard uses pandas grouping, NumPy mean and median, and a Seaborn/Matplotlib scatter plot. The chart describes the data; it does not prove that study hours cause a particular score. Django's ORM stores the records in SQLite. Python's built-in `json`, `re` (via Django's regex validator), and `sqlite3` modules need no `uv add`.

## Development

Add dependencies with `uv add package-name` and commit both `pyproject.toml` and `uv.lock`. After changing a model, run `uv run python manage.py makemigrations` and commit the migration. Run checks with:

```sh
uv run python manage.py check
uv run python manage.py test
```

This is a local educational development app, with Django debug settings and no login protecting the dashboard. Do not expose the development server or use it for sensitive real data without adding authentication and production configuration.
