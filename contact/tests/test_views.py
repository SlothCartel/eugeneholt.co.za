"""Phase 6 view/workflow tests: GET rendering, valid POST persistence with
privacy/IP metadata, Post/Redirect/Get, invalid POST behaviour, success-page
safety and CSRF enforcement (spec §27–§30).

Phase 9: valid-POST helpers mint a signed form token (the Phase 9 time trap)
so these regression tests exercise the ordinary validation/persistence paths.
Exhaustive anti-spam behaviour is covered in test_antispam.py.
"""

from datetime import timedelta

import pytest
from django.core import mail, signing
from django.test import Client
from django.urls import reverse
from django.utils import timezone

from contact import antispam
from contact.models import ContactSubmission
from contact.services import hash_ip

pytestmark = pytest.mark.django_db

VALID_USER_AGENT = "Mozilla/5.0 (Phase 6 workflow test)"


def valid_post_data():
    return {
        "name": "John Smith",
        "company": "Acme Engineering",
        "email": "john@acme.co.za",
        "company_description": "We manufacture industrial pumps.",
        "problem": "Quotations are assembled by hand in spreadsheets and emailed one at a time.",
        "current_tools": "Spreadsheets and email.",
        "privacy_acknowledged": "on",
    }


def make_form_token(ip="127.0.0.1", age_seconds=60):
    """Mint a valid signed form token rendered `age_seconds` ago for `ip`."""
    rendered_at = timezone.now() - timedelta(seconds=age_seconds)
    return signing.TimestampSigner(salt=antispam.TOKEN_SALT).sign(
        f"{rendered_at.isoformat()}|{hash_ip(ip)}"
    )


def with_token(data):
    """Return a copy of `data` carrying a valid signed form token."""
    payload = dict(data)
    payload.setdefault("form_token", make_form_token())
    return payload


def post_contact(data=None, **client_kwargs):
    payload = with_token(valid_post_data() if data is None else data)
    client = Client(**client_kwargs)
    return client.post(
        reverse("contact:contact"),
        data=payload,
        HTTP_USER_AGENT=VALID_USER_AGENT,
    )


# --------------------------------------------------------------------- #
# GET rendering                                                          #
# --------------------------------------------------------------------- #
class TestContactGet:
    def test_contact_returns_200(self, client):
        response = client.get(reverse("contact:contact"))
        assert response.status_code == 200

    def test_hero_copy_present(self, client):
        html = client.get(reverse("contact:contact")).content.decode()
        assert "FREE INITIAL CONSULTATION" in html
        assert "Let's see whether software can improve the way your business works." in html
        assert (
            "I offer a free initial consultation of up to one hour to understand the process "
            "you want to improve and determine whether custom software is the right approach."
        ) in html
        assert "You do not need a specification or a technical solution in mind." in html

    def test_all_form_fields_present(self, client):
        html = client.get(reverse("contact:contact")).content.decode()
        for name in (
            "name",
            "company",
            "email",
            "company_description",
            "problem",
            "current_tools",
            "privacy_acknowledged",
        ):
            assert f'name="{name}"' in html

    def test_labels_helpers_and_privacy_text(self, client):
        html = client.get(reverse("contact:contact")).content.decode()
        assert "Your name" in html
        assert "Company" in html
        assert "Email address" in html
        assert "What does your company do?" in html
        assert "A sentence or two is enough." in html
        assert "What process or problem would you like to improve?" in html
        assert (
            "Describe how it works today and what is causing difficulty. "
            "Technical detail is not required."
        ) in html
        assert "What do you currently use?" in html
        assert (
            "For example: spreadsheets, email, existing software or a manual process."
        ) in html

    def test_privacy_acknowledgement_and_link(self, client):
        html = client.get(reverse("contact:contact")).content.decode()
        assert (
            "I understand that the information I submit will be stored and used to respond to "
            "my enquiry in accordance with the"
        ) in html
        assert '<a href="/privacy/" class="link-text">Privacy Policy</a>' in html

    def test_submit_button_and_support_text(self, client):
        html = client.get(reverse("contact:contact")).content.decode()
        assert "Request a free consultation" in html
        assert (
            "No obligation. I will use the email address above to respond directly."
        ) in html

    def test_csrf_token_present(self, client):
        html = client.get(reverse("contact:contact")).content.decode()
        assert "csrfmiddlewaretoken" in html

    def test_internal_fields_not_exposed(self, client):
        html = client.get(reverse("contact:contact")).content.decode()
        for token in (
            "internal_notes",
            "ip_hash",
            "notification_sent",
            "notification_sent_at",
            "privacy_acknowledged_at",
            "status",
        ):
            assert token not in html

    def test_get_does_not_create_submissions(self, client):
        client.get(reverse("contact:contact"))
        assert ContactSubmission.objects.count() == 0


# --------------------------------------------------------------------- #
# Success page                                                           #
# --------------------------------------------------------------------- #
class TestThanksPage:
    def test_thanks_returns_200(self, client):
        response = client.get(reverse("contact:thanks"))
        assert response.status_code == 200

    def test_thanks_content(self, client):
        html = client.get(reverse("contact:thanks")).content.decode()
        assert "Thanks. I've received your enquiry." in html
        assert (
            "I will review what you have sent and reply directly to the email address "
            "you provided."
        ) in html
        assert (
            "The first conversation is exploratory. There is no obligation to proceed with "
            "a project."
        ) in html
        assert 'href="/"' in html
        assert "Return home" in html

    def test_thanks_displays_no_personal_data(self, client):
        post_contact()
        html = Client().get(reverse("contact:thanks")).content.decode()
        assert "John Smith" not in html
        assert "Acme Engineering" not in html
        assert "john@acme.co.za" not in html
        assert "spreadsheets" not in html

    def test_post_to_thanks_rejected(self):
        response = Client().post(reverse("contact:thanks"), data={})
        assert response.status_code == 405

    def test_put_to_thanks_rejected(self):
        response = Client().put(reverse("contact:thanks"), data={})
        assert response.status_code == 405

    def test_delete_to_thanks_rejected(self):
        response = Client().delete(reverse("contact:thanks"))
        assert response.status_code == 405

    def test_thanks_get_creates_no_data(self, client):
        client.get(reverse("contact:thanks"))
        assert ContactSubmission.objects.count() == 0


# --------------------------------------------------------------------- #
# Valid POST: persistence, metadata, PRG                                 #
# --------------------------------------------------------------------- #
class TestValidPost:
    def test_creates_exactly_one_submission(self):
        post_contact()
        assert ContactSubmission.objects.count() == 1

    def test_redirects_to_thanks(self):
        response = post_contact()
        assert response.status_code == 302
        assert response.url == reverse("contact:thanks")
        assert response.url == "/contact/thanks/"

    def test_stores_all_public_form_values(self):
        data = valid_post_data()
        post_contact(data)
        submission = ContactSubmission.objects.get()
        for field in (
            "name",
            "company",
            "email",
            "company_description",
            "problem",
            "current_tools",
        ):
            assert getattr(submission, field) == data[field]

    def test_records_privacy_notice_version(self, settings):
        assert settings.PRIVACY_NOTICE_VERSION
        post_contact()
        assert ContactSubmission.objects.get().privacy_notice_version == (
            settings.PRIVACY_NOTICE_VERSION
        )

    def test_records_privacy_acknowledgement_timestamp(self):
        post_contact()
        submission = ContactSubmission.objects.get()
        assert submission.privacy_acknowledged_at is not None

    def test_records_user_agent(self):
        post_contact()
        assert ContactSubmission.objects.get().user_agent == VALID_USER_AGENT

    def test_stores_ip_hash_not_raw_ip(self):
        response = post_contact()
        submission = ContactSubmission.objects.get()
        # The test client's REMOTE_ADDR is 127.0.0.1 (testserver).
        assert submission.ip_hash == hash_ip("127.0.0.1")
        assert submission.ip_hash != "127.0.0.1"
        assert "127.0.0.1" not in response.url
        assert submission.ip_hash != ""
        assert len(submission.ip_hash) == 64

    def test_ip_hash_deterministic_per_ip(self):
        assert hash_ip("203.0.113.9") == hash_ip("203.0.113.9")
        assert hash_ip("203.0.113.9") != hash_ip("203.0.113.10")
        assert hash_ip("203.0.113.9") != hash_ip("")

    def test_raw_ip_never_persisted_anywhere_in_row(self):
        post_contact()
        values = list(ContactSubmission.objects.get().__dict__.values())
        assert "127.0.0.1" not in values

    def test_default_status_and_notification_defaults(self):
        post_contact()
        submission = ContactSubmission.objects.get()
        assert submission.status == "new"
        assert submission.get_status_display() == "New"
        assert submission.notification_sent is False
        assert submission.notification_sent_at is None
        assert submission.internal_notes == ""

    def test_no_email_sent(self):
        post_contact()
        assert len(mail.outbox) == 0

    def test_refreshing_thanks_does_not_resubmit(self, client):
        post_contact()
        response = client.get(reverse("contact:thanks"))
        assert response.status_code == 200
        assert ContactSubmission.objects.count() == 1

    def test_second_get_of_thanks_still_one_submission(self, client):
        post_contact()
        for _ in range(3):
            client.get(reverse("contact:thanks"))
        assert ContactSubmission.objects.count() == 1


# --------------------------------------------------------------------- #
# Invalid POST: errors and value preservation                            #
# --------------------------------------------------------------------- #
class TestInvalidPost:
    @pytest.mark.parametrize(
        ("field", "error_fragment"),
        [
            ("name", "This field is required."),
            ("company", "This field is required."),
            ("email", "This field is required."),
            ("problem", "This field is required."),
            ("privacy_acknowledged", "This field is required."),
        ],
    )
    def test_missing_required_fields_render_errors(self, client, field, error_fragment):
        data = valid_post_data()
        data.pop(field)
        response = client.post(reverse("contact:contact"), data=with_token(data))
        assert response.status_code == 200
        html = response.content.decode()
        assert error_fragment in html
        assert ContactSubmission.objects.count() == 0

    def test_invalid_email_rejected(self, client):
        data = valid_post_data()
        data["email"] = "not-an-email"
        response = client.post(reverse("contact:contact"), data=with_token(data))
        assert response.status_code == 200
        assert "Enter a valid email address." in response.content.decode()
        assert ContactSubmission.objects.count() == 0

    def test_whitespace_only_required_values_rejected(self, client):
        data = valid_post_data()
        data["name"] = "   "
        data["problem"] = " \n\t"
        response = client.post(reverse("contact:contact"), data=with_token(data))
        assert response.status_code == 200
        assert ContactSubmission.objects.count() == 0

    @pytest.mark.parametrize(
        ("field", "length"),
        [
            ("name", 121),
            ("company", 161),
            ("email", 255),
            ("company_description", 1001),
            ("problem", 5001),
            ("current_tools", 1501),
        ],
    )
    def test_maximum_length_exceeded_rejected(self, client, field, length):
        data = valid_post_data()
        data[field] = "a" * length
        response = client.post(reverse("contact:contact"), data=with_token(data))
        assert response.status_code == 200
        assert ContactSubmission.objects.count() == 0

    def test_error_rendered_with_its_field(self, client):
        data = valid_post_data()
        data["email"] = "not-an-email"
        response = client.post(reverse("contact:contact"), data=with_token(data))
        html = response.content.decode()
        assert 'id="id_email_error"' in html
        assert 'aria-describedby="id_email_error"' in html or (
            "id_email_error" in html
        )

    def test_valid_values_survive_invalid_submission(self, client):
        data = valid_post_data()
        data["company"] = ""  # company invalid; everything else valid
        response = client.post(reverse("contact:contact"), data=with_token(data))
        html = response.content.decode()
        assert response.status_code == 200
        assert 'value="John Smith"' in html
        assert 'value="john@acme.co.za"' in html
        assert "Quotations are assembled by hand in spreadsheets" in html
        # The invalid field itself renders empty again.
        assert 'id="id_company"' in html

    def test_optional_values_survive_invalid_submission(self, client):
        data = valid_post_data()
        data["problem"] = ""
        response = client.post(reverse("contact:contact"), data=with_token(data))
        assert "We manufacture industrial pumps." in response.content.decode()

    def test_no_email_sent_on_invalid_post(self, client):
        data = valid_post_data()
        data["name"] = ""
        client.post(reverse("contact:contact"), data=with_token(data))
        assert len(mail.outbox) == 0


# --------------------------------------------------------------------- #
# Workflow safety                                                        #
# --------------------------------------------------------------------- #
class TestWorkflowSafety:
    def test_csrf_enforced(self):
        response = post_contact(enforce_csrf_checks=True)
        assert response.status_code == 403
        assert ContactSubmission.objects.count() == 0

    def test_failed_csrf_post_then_valid_post_succeeds(self):
        post_contact(enforce_csrf_checks=True)
        post_contact()
        assert ContactSubmission.objects.count() == 1

    def test_empty_post_rejected(self, client):
        response = client.post(reverse("contact:contact"), data={})
        assert response.status_code == 200
        assert ContactSubmission.objects.count() == 0
