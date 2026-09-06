"""Contact anti-spam services (Phase 9, spec §61).

Four server-side controls, all working without JavaScript and all backed by
existing Django mechanisms:

* Honeypot — a hidden `website` field that genuine users never see or fill.
* Signed form timestamp — a ``TimestampSigner`` token minted at render time
  and bound to the client's hashed IP, validated server-side on POST.
* Minimum completion time — submissions completed faster than
  ``settings.CONTACT_MIN_SUBMISSION_SECONDS`` are rejected.
* Rate limiting — per hashed-IP attempt ledger (``ContactAttempt``) shared
  through the SQLite database so enforcement is consistent across multiple
  Gunicorn workers. Process-local caches are deliberately not used.

Privacy: no raw IP address is ever stored or logged; only the Phase 6
``hash_ip()`` HMAC is used as the identity. Rejection logging records the
category and the hashed IP only — never payloads, tokens or enquiry content.

Rejections never create a ``ContactSubmission`` and never raise a server
error: the view renders the form with a plain-language, non-disclosing
message instead.
"""

import logging
from dataclasses import dataclass
from datetime import datetime, timedelta

from django.conf import settings
from django.core import signing
from django.utils import timezone

from .models import ContactAttempt
from .services import hash_ip

logger = logging.getLogger(__name__)

# Salt keeps the form-timing token namespace distinct from other signed data.
TOKEN_SALT = "contact.form.timing"

# POST field names for the anti-spam controls. `website` is the honeypot
# (spec §61); `form_token` carries the signed render timestamp.
HONEYPOT_FIELD = "website"
TOKEN_FIELD = "form_token"

# Rejection categories (spec §62 allows logging the rejection reason).
HONEYPOT = "honeypot"
TOKEN_MISSING = "token_missing"
TOKEN_INVALID = "token_invalid"
TOKEN_EXPIRED = "token_expired"
TOO_FAST = "too_fast"
RATE_LIMIT_ATTEMPTS = "rate_limit_attempts"
RATE_LIMIT_SUCCESSFUL = "rate_limit_successful"

# Plain-language messages. Genuine users get enough to recover; the anti-spam
# mechanics themselves are not disclosed (spec §61/§62).
MESSAGE_GENERIC = (
    "Your submission could not be accepted. Please check the form and try again."
)
MESSAGE_TOKEN = (
    "This form could not be validated. Please reload the page and try again."
)
MESSAGE_EXPIRED = "This form has expired. Please reload the page and try again."
MESSAGE_TOO_FAST = (
    "The form was submitted too quickly. Please take a moment to complete it "
    "and try again."
)
MESSAGE_RATE_LIMITED = (
    "You have submitted several enquiries recently. Please try again later."
)


@dataclass(frozen=True)
class Rejection:
    """A deterministic anti-spam rejection outcome."""

    category: str
    message: str


def _client_ip_hash(request) -> str:
    """Hashed identity for the request.

    REMOTE_ADDR only — forwarded headers are not trusted until the Phase 16
    proxy-chain review. Raw IP addresses never leave this function.
    """
    client_ip = request.META.get("REMOTE_ADDR", "")
    return hash_ip(client_ip) if client_ip else ""


def mint_form_token(request) -> str:
    """Mint the signed form-timestamp token rendered with the form.

    Signs the render timestamp together with the client's hashed IP so a
    token cannot be harvested from one visitor and replayed from another.
    """
    return signing.TimestampSigner(salt=TOKEN_SALT).sign(
        f"{timezone.now().isoformat()}|{_client_ip_hash(request)}"
    )


def check_honeypot(post_data) -> Rejection | None:
    """Reject if the hidden honeypot field was filled in."""
    if (post_data.get(HONEYPOT_FIELD) or "").strip():
        return Rejection(HONEYPOT, MESSAGE_GENERIC)
    return None


def check_form_token(post_data, request) -> Rejection | None:
    """Validate the signed form timestamp and minimum completion time.

    Returns a Rejection for: missing token, tampered/foreign token, expired
    token, or a completion faster than the configured minimum. The signature
    check means a plain client-controlled timestamp cannot bypass the timing
    check; only this server can mint a valid token.
    """
    token = post_data.get(TOKEN_FIELD) or ""
    if not token:
        return Rejection(TOKEN_MISSING, MESSAGE_TOKEN)

    max_age = settings.CONTACT_FORM_TOKEN_MAX_AGE_SECONDS
    try:
        value = signing.TimestampSigner(salt=TOKEN_SALT).unsign(token, max_age=max_age)
    except signing.SignatureExpired:
        return Rejection(TOKEN_EXPIRED, MESSAGE_EXPIRED)
    except signing.BadSignature:
        return Rejection(TOKEN_INVALID, MESSAGE_TOKEN)

    try:
        rendered_at_raw, token_ip_hash = value.split("|", 1)
    except ValueError:
        return Rejection(TOKEN_INVALID, MESSAGE_TOKEN)

    if token_ip_hash != _client_ip_hash(request):
        # Valid signature but minted for a different client identity.
        return Rejection(TOKEN_INVALID, MESSAGE_TOKEN)

    try:
        rendered_at = datetime.fromisoformat(rendered_at_raw)
    except ValueError:
        return Rejection(TOKEN_INVALID, MESSAGE_TOKEN)

    elapsed = (timezone.now() - rendered_at).total_seconds()
    if elapsed < settings.CONTACT_MIN_SUBMISSION_SECONDS:
        return Rejection(TOO_FAST, MESSAGE_TOO_FAST)
    return None


def _expired_cutoff():
    return timezone.now() - timedelta(
        seconds=settings.CONTACT_RATE_LIMIT_WINDOW_SECONDS
    )


def record_attempt(ip_hash: str, successful: bool) -> ContactAttempt:
    """Persist one ledger row for a contact POST attempt.

    Rejected and invalid POSTs are recorded too (they count toward the
    POST-attempt limit); only genuinely saved submissions are successful.
    Returns the created row so the caller can mark it successful after the
    enquiry is saved.
    """
    return ContactAttempt.objects.create(ip_hash=ip_hash, successful=successful)


def mark_attempt_successful(attempt: ContactAttempt) -> None:
    """Flag an attempt row as having produced a saved enquiry."""
    attempt.successful = True
    attempt.save(update_fields=["successful"])


def prune_expired_attempts() -> None:
    """Delete ledger rows older than the rate-limit window.

    Called on each contact POST; keeps the shared table bounded to roughly
    one hour of hashed-IP identity rows with no enquiry content attached.
    """
    ContactAttempt.objects.filter(attempted_at__lt=_expired_cutoff()).delete()


def check_rate_limits(ip_hash: str) -> Rejection | None:
    """Enforce the per-hashed-IP hourly limits (spec §61).

    Counts use rows recorded *before* the current POST, so the boundaries are
    exact: attempts 1–15 are allowed and the 16th is blocked; successful
    submissions 1–5 are allowed and the 6th is blocked. Successes also count
    as attempts because every POST writes exactly one ledger row.
    """
    cutoff = _expired_cutoff()
    recent = ContactAttempt.objects.filter(ip_hash=ip_hash, attempted_at__gt=cutoff)
    if recent.count() >= settings.CONTACT_RATE_LIMIT_MAX_ATTEMPTS:
        return Rejection(RATE_LIMIT_ATTEMPTS, MESSAGE_RATE_LIMITED)
    if recent.filter(successful=True).count() >= settings.CONTACT_RATE_LIMIT_MAX_SUCCESSFUL:
        return Rejection(RATE_LIMIT_SUCCESSFUL, MESSAGE_RATE_LIMITED)
    return None


def log_rejection(category: str, ip_hash: str) -> None:
    """Log a rejection reason with non-sensitive metadata only (spec §62)."""
    logger.warning(
        "contact.antispam rejected category=%s ip_hash=%s", category, ip_hash
    )
