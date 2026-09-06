"""Local development settings. Used by default for runserver, pytest and shell."""

from .base import *  # noqa: F403

DEBUG = True

ALLOWED_HOSTS = ["localhost", "127.0.0.1", "testserver"]

# Development-only fallback secret key. Production uses DJANGO_SECRET_KEY.
SECRET_KEY = "django-insecure-local-development-only-not-for-production"

# Email dumped to the console during local development.
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
