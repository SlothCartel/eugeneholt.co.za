"""Contact workflow helpers (Phase 6).

IP hashing (spec §33): raw IP addresses are never persisted. Only a salted
one-way hash is stored, giving Phase 9 rate limiting a stable per-IP key
without keeping identifying data in the application database.
"""

import hashlib
import hmac

from django.conf import settings


def _salt() -> bytes:
    """Salt material for the IP hash, from server-side configuration only.

    Production sets DJANGO_IP_HASH_SALT (settings.IP_HASH_SALT). Local
    development falls back to a value derived from the active SECRET_KEY, so
    no hard-coded public salt ever exists in source control.
    """
    configured = getattr(settings, "IP_HASH_SALT", "")
    if configured:
        source = configured
    else:
        source = f"eugeneholt-contact-ip-hash:{settings.SECRET_KEY}"
    return source.encode("utf-8")


def hash_ip(value: str) -> str:
    """Return a deterministic salted one-way hash of an IP address (hex)."""
    return hmac.new(_salt(), value.encode("utf-8"), hashlib.sha256).hexdigest()
