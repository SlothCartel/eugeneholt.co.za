# eugeneholt.co.za

Client acquisition website for Eugene Holt — custom business software and automation.

Server-rendered Django 5.2 LTS, SQLite, Tailwind CSS 4.x. See `planning/spec.md` for the full specification.

## Local development setup

Requirements: Python 3.14+ (via [uv](https://docs.astral.sh/uv/)), Node.js 20+.

```bash
# 1. Python environment and dependencies
uv sync

# 2. Frontend tooling and compiled stylesheet
npm install
npm run build:css

# 3. Database
uv run manage.py migrate

# 4. Development superuser (local only; credentials are never committed)
uv run manage.py createsuperuser

# 5. Run the development server
uv run manage.py runserver
```

Visit:

- <http://127.0.0.1:8000/> — home (placeholder)
- <http://127.0.0.1:8000/services/> (placeholder)
- <http://127.0.0.1:8000/work/> (placeholder)
- <http://127.0.0.1:8000/contact/> (placeholder)
- <http://127.0.0.1:8000/privacy/> (placeholder)
- <http://127.0.0.1:8000/admin/> — Django admin

## Testing and linting

```bash
uv run pytest
uv run ruff check .
```

## Environment configuration

`.env.example` documents the environment variables. Copy it to `.env` for local overrides; secrets stay out of Git.