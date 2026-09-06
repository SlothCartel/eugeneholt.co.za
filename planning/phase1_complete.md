# Phase 1 Completion — Project Foundation

**Status:** Complete (all green criteria verified)
**Date:** 2026-09-06
**Implementation commit:** `df8af7cda9b14a4f42003c1a0bea82c0834b07bc`

## What was implemented

- Django 5.2 LTS project (Django 5.2.17, the current 5.2 LTS patch release) on Python 3.14,
  environment managed with uv (`pyproject.toml` + `uv.lock`).
- Split settings: `config/settings/base.py`, `local.py`, `production.py`.
- `core` and `contact` apps registered, with placeholder views.
- URL structure: `/`, `/services/`, `/work/`, `/contact/`, `/privacy/`, `/admin/`
  (admin path configurable via `ADMIN_URL` env var).
- SQLite with WAL journal mode, `synchronous=NORMAL`, 5000 ms busy timeout,
  path overridable via `DATABASE_PATH`.
- Server-rendered template shell (`templates/base.html`) referencing the compiled
  stylesheet; placeholder pages for all Phase 1 routes; minimal error templates
  for 404/500 (final copy deferred to later phases per plan).
- Tailwind CSS 4.x build pipeline (`@tailwindcss/cli` 4.3.3 via npm);
  `static/src/app.css` → `static/dist/app.css` (`npm run build:css`).
- pytest + pytest-django smoke tests (routes, admin auth, stylesheet wiring).
- Ruff configured and clean.
- `.env.example` documenting all spec §76 variables with no secret values.
- `.gitignore` excluding venv, caches, db, secrets, node_modules, build output.
- README with local setup instructions.

## Key files created

- `manage.py`, `pyproject.toml`, `uv.lock`, `package.json`, `package-lock.json`
- `config/` (settings split, urls, wsgi, asgi)
- `core/` (views, urls, context_processors, admin branding, tests)
- `contact/` (placeholder view/urls, admin stub, tests)
- `templates/` (base, core pages, contact page, errors/404, errors/500)
- `static/src/app.css`, `static/dist/` (generated, gitignored)
- `content/work/` placeholder directory
- `.env.example`, `.gitignore`, `README.md`
- Planning documents added to Git unchanged as the initial tracked state of the
  protected `planning/` directory.

## Validation performed (all passing)

| Check | Command | Result |
|---|---|---|
| Django version | `uv run python -m django --version` | 5.2.17 |
| Full test suite | `uv run pytest` | 11 passed |
| Ruff | `uv run ruff check .` | All checks passed |
| System checks | `uv run manage.py check` | no issues |
| Migration drift | `uv run manage.py makemigrations --check --dry-run` | No changes detected |
| Fresh SQLite apply | `uv run manage.py migrate` (fresh db) | all applied OK |
| Tailwind build | `npm run build:css` | success (v4.3.3, minified output) |
| Routes | curl against `runserver` | `/` `/services/` `/work/` `/contact/` `/privacy/` all 200 |
| Compiled stylesheet | `curl /static/dist/app.css` | 200, referenced by rendered pages |
| Admin login flow | `/admin/` → 302 → `/admin/login/` 200; POST login with dev superuser → 302 → admin index 200 | works |
| Dev server startup | `manage.py runserver` log | no warnings or errors |
| SQLite pragmas (via Django connection) | PRAGMA checks | journal_mode=wal, synchronous=1 (NORMAL), busy_timeout=5000, foreign_keys=1 |
| Production settings import | `manage.py check --deploy --settings=config.settings.production` (with env key) | only expected deferred warnings (HSTS per spec §60) |

A local development superuser was created with `createsuperuser` and used to
verify admin authentication; credentials are not committed (dev database and
`.env` are gitignored).

## Deviations from the written plan/spec

1. **Spec §36 shows `Dockerfile` and `compose.prod.yaml` at root** — deferred to
   Phase 13 (production infrastructure) as defined by `implementation_phases.md`.
2. **`config/admin.py`** was initially used for admin site branding but is never
   imported by Django (config is not an app); branding moved to `core/admin.py`.
3. **`static/dist/` is gitignored** as a generated build artifact; it is rebuilt
   with `npm run build:css`. Spec §41 routes static serving through
   `collectstatic` + Nginx in production (Phase 13+); Phase 1 relies on the
   development static serving path.
4. **WAL mode** is set via SQLite `init_command` pragmas (`journal_mode`,
   `synchronous`, `busy_timeout`, `foreign_keys`) — verified active through the
   Django database connection.
5. **Contact app has no model in Phase 1** (by design — Phase 6), so its
   migrations package contains only `__init__.py`; `makemigrations --check` is
   clean.

## Remaining risks

- Python 3.14 + Django 5.2.17 was verified empirically (install, checks, full
  test suite); no compatibility issues found.
- The dev superuser password used for manual verification should be treated as
  throwaway; create a fresh superuser per machine with `createsuperuser`.
