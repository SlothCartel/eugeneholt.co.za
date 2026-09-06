"""
Shared Django settings for eugeneholt.co.za.

Environment-specific settings live in local.py and production.py.
Values here are safe defaults for any environment.
"""

import os
from pathlib import Path

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent.parent

# SECURITY WARNING: no secret key in base — local.py uses a development key,
# production.py requires DJANGO_SECRET_KEY from the environment.
SECRET_KEY = None

# SECURITY WARNING: don't run with debug turned on in production.
DEBUG = False

ALLOWED_HOSTS: list[str] = []

# Canonical public origin (Phase 10). Used for every canonical/OG/JSON-LD/
# sitemap URL the site emits, so metadata can never disagree with itself.
# The apex domain is canonical; www redirects to it in production.
SITE_ORIGIN = os.environ.get("DJANGO_SITE_ORIGIN", "https://eugeneholt.co.za")

# Admin URL (moved from an inline env read in config/urls.py so the URL
# configuration and the Phase 10 noindex middleware share one value).
ADMIN_URL = os.environ.get("ADMIN_URL", "admin/")

# Application definition

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "core",
    "contact",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    # Phase 10 (spec §53): noindex header for admin + contact success.
    "core.middleware.NoindexMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "core.context_processors.site",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"

# Database
# SQLite is a deliberate project decision (spec §34): the public site performs
# almost no writes. DATABASE_PATH allows production to point at a persistent
# volume while local development uses a file in the repository root.

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": os.environ.get("DATABASE_PATH", str(BASE_DIR / "db.sqlite3")),
        "OPTIONS": {
            "init_command": (
                "PRAGMA journal_mode=WAL;"
                "PRAGMA synchronous=NORMAL;"
                "PRAGMA foreign_keys=ON;"
                "PRAGMA busy_timeout=5000;"
            ),
        },
    },
}

# Password validation

AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]

# Internationalization

LANGUAGE_CODE = "en-gb"
TIME_ZONE = "Africa/Johannesburg"
USE_I18N = True
USE_TZ = True

# Static files (CSS, JavaScript, Images)

STATIC_URL = "static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"

# Default primary key field type

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# Privacy notice version recorded with every contact submission (Phase 6;
# spec §59 anticipates a version string such as 2026-09-01). The final
# production value is finalised in Phase 9 via DJANGO_PRIVACY_NOTICE_VERSION.
PRIVACY_NOTICE_VERSION = os.environ.get("DJANGO_PRIVACY_NOTICE_VERSION", "2026-09-01")

# Anti-spam configuration (Phase 9, spec §61).
# Minimum plausible form completion time in seconds; submissions completed
# faster than this (measured server-side against the signed render timestamp)
# are rejected. Spec §61 gives "under approximately 2 seconds" as the example.
CONTACT_MIN_SUBMISSION_SECONDS = float(
    os.environ.get("DJANGO_CONTACT_MIN_SUBMISSION_SECONDS", "2")
)

# Signed form-timing token lifetime in seconds (12 hours). Intentional and
# documented: a valid form left open longer must be reloaded to obtain a fresh
# signed token; the rejection is recoverable and does not create an enquiry.
CONTACT_FORM_TOKEN_MAX_AGE_SECONDS = int(
    os.environ.get("DJANGO_CONTACT_FORM_TOKEN_MAX_AGE_SECONDS", str(12 * 3600))
)

# Per-hashed-IP rate limits (spec §61): at most 5 successful submissions and
# at most 15 POST attempts per rolling window, per hashed IP. Backed by the
# shared ContactAttempt ledger table so enforcement is consistent across
# multiple Gunicorn workers (process-local caches are deliberately not used).
CONTACT_RATE_LIMIT_WINDOW_SECONDS = int(
    os.environ.get("DJANGO_CONTACT_RATE_LIMIT_WINDOW_SECONDS", "3600")
)
CONTACT_RATE_LIMIT_MAX_SUCCESSFUL = int(
    os.environ.get("DJANGO_CONTACT_RATE_LIMIT_MAX_SUCCESSFUL", "5")
)
CONTACT_RATE_LIMIT_MAX_ATTEMPTS = int(
    os.environ.get("DJANGO_CONTACT_RATE_LIMIT_MAX_ATTEMPTS", "15")
)

# Retention (Phase 9, spec §59): non-client/closed enquiries older than this
# are eligible for deletion by purge_old_contact_submissions.
CONTACT_RETENTION_DAYS = int(os.environ.get("DJANGO_CONTACT_RETENTION_DAYS", "365"))

# Salt for the one-way contact-submission IP hash (spec §33). Server-side
# configuration only — never a hard-coded public value. Production sets
# DJANGO_IP_HASH_SALT via the environment; local development falls back to a
# SECRET_KEY-derived salt (see contact.services._salt).
IP_HASH_SALT = os.environ.get("DJANGO_IP_HASH_SALT", "")
