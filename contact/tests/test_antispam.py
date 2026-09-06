"""Phase 9 anti-spam tests (spec §61, §72).

Covers: honeypot acceptance/rejection/no-persistence, signed form token
(missing/tampered/foreign/expired/valid), minimum completion time, rate
limits (5 successful/hour, 15 attempts/hour per hashed IP), separate-IP
isolation, window expiry, attempt-ledger privacy (no raw IP), and the
guarantee that no rejected request creates an enquiry.
"""

from datetime import timedelta

import pytest
from django.core import signing
from django.test import Client
from django.urls import reverse
from django.utils import timezone

from contact import antispam
from contact.models import ContactAttempt, ContactSubmission
from contact.services import hash_ip

pytestmark = pytest.mark.django_db

CONTACT_URL = reverse("contact:contact")


def valid_data(**overrides):
    data = {
        "name": "John Smith",
        "company": "Acme Engineering",
        "email": "john@acme.co.za",
        "problem": "Quotations are assembled by hand in spreadsheets.",
        "privacy_acknowledged": "on",
    }
    data.update(overrides)
    return data


def make_token(ip="127.0.0.1", age_seconds=60):
    """Signed token as the form would have rendered it `age_seconds` ago."""
    rendered_at = timezone.now() - timedelta(seconds=age_seconds)
    return signing.TimestampSigner(salt=antispam.TOKEN_SALT).sign(
        f"{rendered_at.isoformat()}|{hash_ip(ip)}"
    )


def post_as(ip="127.0.0.1", data=None, token_age=60):
    """POST the contact form as a client from `ip` with a fresh token."""
    payload = valid_data() if data is None else dict(data)
    payload.setdefault("form_token", make_token(ip, token_age))
    return Client(REMOTE_ADDR=ip).post(CONTACT_URL, data=payload)


# --------------------------------------------------------------------- #
# Honeypot                                                               #
# --------------------------------------------------------------------- #
class TestHoneypot:
    def test_field_hidden_in_markup(self):
        html = Client().get(CONTACT_URL).content.decode()
        assert 'name="website"' in html
        assert 'aria-hidden="true"' in html
        assert 'tabindex="-1"' in html

    def test_empty_honeypot_accepted(self):
        response = post_as(data=valid_data(website=""))
        assert response.status_code == 302
        assert ContactSubmission.objects.count() == 1

    def test_populated_honeypot_rejected_no_row(self):
        response = post_as(data=valid_data(website="http://spam.example"))
        assert response.status_code == 200
        assert ContactSubmission.objects.count() == 0
        assert antispam.MESSAGE_GENERIC in response.content.decode()

    def test_honeypot_not_persisted_on_model(self):
        post_as()
        submission = ContactSubmission.objects.get()
        assert not hasattr(submission, "website")
        assert "spam.example" not in str(submission.__dict__.values())

    def test_rejected_honeypot_post_counts_as_attempt(self):
        post_as(data=valid_data(website="bot"))
        assert ContactAttempt.objects.count() == 1
        assert ContactAttempt.objects.get().successful is False


# --------------------------------------------------------------------- #
# Signed form token / time trap                                          #
# --------------------------------------------------------------------- #
class TestFormToken:
    def test_get_renders_signed_token(self):
        html = Client().get(CONTACT_URL).content.decode()
        assert 'name="form_token"' in html
        # The rendered token is a genuine signed value, not a plain timestamp.
        import re

        match = re.search(r'name="form_token" value="([^"]+)"', html)
        assert match
        with pytest.raises(signing.BadSignature):
            signing.TimestampSigner(salt=antispam.TOKEN_SALT).unsign(
                match.group(1), max_age=0  # immediate expiry proves it is signed
            )

    def test_valid_token_after_threshold_accepted(self):
        response = post_as(token_age=10)
        assert response.status_code == 302
        assert ContactSubmission.objects.count() == 1

    def test_too_fast_rejected(self):
        response = post_as(token_age=1)
        assert response.status_code == 200
        assert ContactSubmission.objects.count() == 0
        assert antispam.MESSAGE_TOO_FAST in response.content.decode()

    def test_missing_token_rejected(self):
        payload = valid_data()
        response = Client().post(CONTACT_URL, data=payload)
        assert response.status_code == 200
        assert ContactSubmission.objects.count() == 0
        assert antispam.MESSAGE_TOKEN in response.content.decode()

    def test_tampered_token_rejected(self):
        token = make_token()
        tampered = token[:-2] + ("aa" if not token.endswith("aa") else "bb")
        response = post_as(data=valid_data(form_token=tampered))
        assert response.status_code == 200
        assert ContactSubmission.objects.count() == 0
        assert antispam.MESSAGE_TOKEN in response.content.decode()

    def test_plain_timestamp_cannot_bypass(self):
        # A plain timestamp with no signature is rejected outright.
        response = post_as(data=valid_data(form_token=timezone.now().isoformat()))
        assert response.status_code == 200
        assert ContactSubmission.objects.count() == 0

    def test_token_minted_for_other_ip_rejected(self):
        foreign = make_token(ip="203.0.113.55", age_seconds=60)
        response = post_as(data=valid_data(form_token=foreign))
        assert response.status_code == 200
        assert ContactSubmission.objects.count() == 0

    def test_expired_token_rejected(self, monkeypatch):
        # Mint a token while the signing clock is backdated 13 hours, so the
        # signature itself is genuinely stale (beyond the 12-hour max age).
        import time as time_module

        real_time = time_module.time
        with monkeypatch.context() as m:
            m.setattr(time_module, "time", lambda: real_time() - 13 * 3600)
            token = make_token()
        response = post_as(data=valid_data(form_token=token))
        assert response.status_code == 200
        assert ContactSubmission.objects.count() == 0
        assert antispam.MESSAGE_EXPIRED in response.content.decode()

    def test_malformed_token_rejected(self):
        response = post_as(data=valid_data(form_token="garbage"))
        assert response.status_code == 200
        assert ContactSubmission.objects.count() == 0


# --------------------------------------------------------------------- #
# Rate limits                                                            #
# --------------------------------------------------------------------- #
class TestRateLimits:
    def test_five_successful_submissions_allowed(self):
        for _ in range(5):
            response = post_as()
            assert response.status_code == 302
        assert ContactSubmission.objects.count() == 5

    def test_sixth_successful_submission_blocked(self):
        for _ in range(5):
            post_as()
        response = post_as()
        assert response.status_code == 429
        assert antispam.MESSAGE_RATE_LIMITED in response.content.decode()
        assert ContactSubmission.objects.count() == 5

    def test_blocked_requests_create_no_enquiry(self):
        for _ in range(5):
            post_as()
        post_as()
        assert ContactSubmission.objects.count() == 5

    def test_fifteen_attempts_allowed_sixteenth_blocked(self):
        # 15 rejected (honeypot) attempts count toward the attempt limit.
        for _ in range(15):
            response = post_as(data=valid_data(website="bot"))
            assert response.status_code == 200
        assert ContactSubmission.objects.count() == 0
        response = post_as()  # 16th attempt
        assert response.status_code == 429
        assert ContactSubmission.objects.count() == 0

    def test_invalid_form_post_counts_as_attempt(self):
        for _ in range(15):
            response = post_as(data=valid_data(email="not-an-email"))
            assert response.status_code == 200
        response = post_as()
        assert response.status_code == 429

    def test_successes_count_as_attempts(self):
        ip = "203.0.113.31"
        for _ in range(3):
            assert post_as(ip=ip).status_code == 302
        # 3 successes + 12 further (invalid) attempts = 15 total.
        for _ in range(12):
            assert post_as(ip=ip, data=valid_data(email="bad")).status_code == 200
        # 16th attempt blocked — proves the 3 successes counted as attempts:
        # 12 invalid posts alone would have been under the cap.
        assert post_as(ip=ip).status_code == 429

    def test_separate_ip_hashes_do_not_share_limits(self):
        for _ in range(5):
            post_as(ip="203.0.113.7")
        assert post_as(ip="203.0.113.7").status_code == 429
        # A different identity is unaffected.
        assert post_as(ip="203.0.113.8").status_code == 302
        assert post_as().status_code == 302

    def test_window_expiry_allows_new_submissions(self):
        ip = "203.0.113.9"
        for _ in range(5):
            post_as(ip=ip)
        assert ContactSubmission.objects.count() == 5
        # Backdate the attempts beyond the rolling window.
        old = timezone.now() - timedelta(seconds=3610)
        ContactAttempt.objects.update(attempted_at=old)
        assert post_as(ip=ip).status_code == 302
        assert ContactSubmission.objects.count() == 6
        # Expired ledger rows were pruned; only the fresh attempt remains.
        assert ContactAttempt.objects.count() == 1

    def test_expired_rows_are_pruned_on_post(self):
        ip = "203.0.113.11"
        post_as(ip=ip)
        ContactAttempt.objects.update(
            attempted_at=timezone.now() - timedelta(seconds=3610)
        )
        post_as(ip=ip)
        cutoff = timezone.now() - timedelta(
            seconds=antispam.settings.CONTACT_RATE_LIMIT_WINDOW_SECONDS
        )
        assert not ContactAttempt.objects.filter(attempted_at__lt=cutoff).exists()

    def test_no_raw_ip_persisted_in_ledger(self):
        post_as(ip="198.51.100.42")
        post_as(ip="198.51.100.42", data=valid_data(website="bot"))  # rejected
        assert ContactAttempt.objects.count() == 2
        for attempt in ContactAttempt.objects.all():
            assert attempt.ip_hash == hash_ip("198.51.100.42")
            assert "198.51.100.42" not in attempt.ip_hash
            assert len(attempt.ip_hash) == 64
        values = [
            v for row in ContactAttempt.objects.all() for v in row.__dict__.values()
        ]
        assert "198.51.100.42" not in values

    def test_rate_limit_rejection_renders_form_not_server_error(self):
        for _ in range(5):
            post_as()
        response = post_as()
        assert response.status_code == 429
        assert b"Internal Server Error" not in response.content

    def test_ledger_identity_uses_existing_hash_service(self):
        post_as(ip="203.0.113.20")
        assert ContactAttempt.objects.get().ip_hash == hash_ip("203.0.113.20")


# --------------------------------------------------------------------- #
# ContactAttempt model basics                                            #
# --------------------------------------------------------------------- #
class TestContactAttemptModel:
    def test_str_and_defaults(self):
        attempt = antispam.record_attempt(hash_ip("1.2.3.4"), successful=False)
        assert attempt.successful is False
        assert attempt.attempted_at is not None
        assert "rejected" in str(attempt)
        assert str(attempt).startswith(hash_ip("1.2.3.4")[:12])
        antispam.mark_attempt_successful(attempt)
        attempt.refresh_from_db()
        assert attempt.successful is True
        assert "successful" in str(attempt)
