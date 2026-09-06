"""
Production settings.

Not used in Phase 1; prepared so the deployment phase (13+) can enable them via
DJANGO_SETTINGS_MODULE=config.settings.production. All secrets come from the
environment and are never committed.
"""

import os

from .base import *  # noqa: F403

DEBUG = False

# Fails loudly at import time if the secret key has not been provided.
SECRET_KEY = os.environ["DJANGO_SECRET_KEY"]

ALLOWED_HOSTS = [
    host.strip() for host in os.environ.get("DJANGO_ALLOWED_HOSTS", "").split(",") if host.strip()
]

CSRF_TRUSTED_ORIGINS = [
    origin.strip()
    for origin in os.environ.get("DJANGO_CSRF_TRUSTED_ORIGINS", "").split(",")
    if origin.strip()
]

# Admin URL can be moved off the default path via the ADMIN_URL environment
# variable (consumed in config/urls.py).

# Baseline security settings per spec §60. Final environment-dependent security
# hardening (HSTS tuning, CSP) is completed in later phases.
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = "DENY"
SECURE_REFERRER_POLICY = "strict-origin-when-cross-origin"
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
