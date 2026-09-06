"""ContactSubmission model (Phase 6, spec §33).

The SQLite database is the source of truth for enquiries (spec §34). Raw IP
addresses are never stored; `ip_hash` holds a salted one-way hash only
(see contact.services). The notification fields are dormant placeholders for
the Phase 8 ntfy integration and are never used to gate a submission.
"""

from django.core.validators import MaxLengthValidator
from django.db import models


class ContactAttempt(models.Model):
    """One contact-form POST attempt, for per-hashed-IP rate limiting (Phase 9).

    Deliberate minimal schema addition (spec §61 rate limiting): the site runs
    multiple Gunicorn workers against one shared SQLite database, so a
    process-local cache would not give consistent enforcement. Exactly one row
    is written per contact POST (successful or rejected), and rows older than
    the configured window are pruned on each contact POST. The table stores
    only the salted hashed IP (same Phase 6 hash_ip() identity), the attempt
    time and the success flag — no raw IP, no form content, no user agent.
    """

    ip_hash = models.CharField(
        max_length=64,
        help_text="Salted one-way hash of the client IP; raw IPs are never stored.",
    )
    attempted_at = models.DateTimeField(
        auto_now_add=True,
        help_text="When the POST attempt was received.",
    )
    successful = models.BooleanField(
        default=False,
        help_text="Whether the attempt was saved as a ContactSubmission.",
    )

    class Meta:
        indexes = [models.Index(fields=["ip_hash", "attempted_at"])]

    def __str__(self):
        outcome = "successful" if self.successful else "rejected"
        return f"{self.ip_hash[:12]}… ({outcome} at {self.attempted_at:%Y-%m-%d %H:%M})"


class SubmissionStatus(models.TextChoices):
    """Enquiry lifecycle statuses (spec §33)."""

    NEW = "new", "New"
    REVIEWED = "reviewed", "Reviewed"
    REPLIED = "replied", "Replied"
    QUALIFIED = "qualified", "Qualified"
    NOT_A_FIT = "not_a_fit", "Not a Fit"
    CONVERTED = "converted", "Converted"
    CLOSED = "closed", "Closed"


class ContactSubmission(models.Model):
    """One public contact-form enquiry."""

    # Submitted enquiry content (public form fields, spec §28).
    name = models.CharField(max_length=120)
    company = models.CharField(max_length=160)
    email = models.EmailField(max_length=254)
    company_description = models.TextField(
        blank=True,
        validators=[MaxLengthValidator(1000)],
        help_text="Optional. Maximum 1,000 characters.",
    )
    problem = models.TextField(
        validators=[MaxLengthValidator(5000)],
        help_text="Maximum 5,000 characters.",
    )
    current_tools = models.TextField(
        blank=True,
        validators=[MaxLengthValidator(1500)],
        help_text="Optional. Maximum 1,500 characters.",
    )

    # Timestamps.
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # Privacy/abuse metadata (spec §33). No raw IP field exists.
    ip_hash = models.CharField(
        max_length=64,
        blank=True,
        help_text="Salted one-way hash of the client IP address; raw IPs are never stored.",
    )
    user_agent = models.TextField(blank=True)
    privacy_notice_version = models.CharField(
        max_length=32,
        help_text="Privacy notice version in force when the acknowledgement was made.",
    )
    privacy_acknowledged_at = models.DateTimeField(
        help_text="When the privacy acknowledgement was recorded at submission time.",
    )

    # Internal management fields (Phase 7 admin workflows; never public).
    status = models.CharField(
        max_length=20,
        choices=SubmissionStatus.choices,
        default=SubmissionStatus.NEW,
    )
    internal_notes = models.TextField(
        blank=True,
        help_text="Internal use only; never exposed to or editable through the public form.",
    )

    # ntfy delivery flags (Phase 8). Dormant until then; submission success
    # never depends on notification state.
    notification_sent = models.BooleanField(
        default=False,
        help_text="Whether the Phase 8 ntfy notification was sent successfully.",
    )
    notification_sent_at = models.DateTimeField(
        null=True,
        blank=True,
        help_text="When the notification was sent, if it was.",
    )

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} — {self.company} ({self.created_at:%Y-%m-%d})"
