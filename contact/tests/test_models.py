"""Phase 6 model tests: ContactSubmission schema, defaults, timestamps and
integrity guarantees (spec §33)."""

import pytest
from django.core.exceptions import ValidationError
from django.utils import timezone

from contact.models import ContactSubmission, SubmissionStatus


@pytest.fixture
def submission_data():
    return {
        "name": "John Smith",
        "company": "Acme Engineering",
        "email": "john@acme.co.za",
        "company_description": "We manufacture industrial pumps.",
        "problem": "Quotations are assembled by hand in spreadsheets.",
        "current_tools": "Spreadsheets and email.",
        "privacy_notice_version": "2026-09-01",
        "privacy_acknowledged_at": timezone.now(),
    }


def make_submission(**overrides):
    payload = {
        "name": "John Smith",
        "company": "Acme Engineering",
        "email": "john@acme.co.za",
        "problem": "Quotations are assembled by hand in spreadsheets.",
        "privacy_notice_version": "2026-09-01",
        "privacy_acknowledged_at": timezone.now(),
    }
    payload.update(overrides)
    return ContactSubmission.objects.create(**payload)


@pytest.mark.django_db
class TestContactSubmissionModel:
    def test_model_creation_and_field_values(self, submission_data):
        submission = ContactSubmission.objects.create(**submission_data)
        fetched = ContactSubmission.objects.get(pk=submission.pk)
        for field in (
            "name",
            "company",
            "email",
            "company_description",
            "problem",
            "current_tools",
            "privacy_notice_version",
        ):
            assert getattr(fetched, field) == submission_data[field]

    def test_default_status_is_new(self):
        submission = make_submission()
        assert submission.status == SubmissionStatus.NEW
        assert submission.get_status_display() == "New"

    def test_status_choices_complete(self):
        labels = [choice[1] for choice in SubmissionStatus.choices]
        assert labels == [
            "New",
            "Reviewed",
            "Replied",
            "Qualified",
            "Not a Fit",
            "Converted",
            "Closed",
        ]

    def test_timestamps_are_set_automatically(self):
        submission = make_submission()
        assert submission.created_at is not None
        assert submission.updated_at is not None
        assert submission.privacy_acknowledged_at is not None

    def test_updated_at_advances_on_change(self):
        submission = make_submission()
        original = submission.updated_at
        submission.internal_notes = "Reviewed locally."
        submission.save()
        submission.refresh_from_db()
        assert submission.updated_at > original

    def test_str_representation(self):
        submission = make_submission(name="Jane Doe", company="Beta Mining")
        text = str(submission)
        assert "Jane Doe" in text
        assert "Beta Mining" in text

    @pytest.mark.parametrize(
        ("field", "maximum"),
        [
            ("name", 120),
            ("company", 160),
            ("company_description", 1000),
            ("problem", 5000),
            ("current_tools", 1500),
        ],
    )
    def test_maximum_lengths_enforced(self, field, maximum):
        # Boundary value passes full_clean.
        submission = make_submission(**{field: "a" * maximum})
        submission.full_clean()  # raises nothing

        with pytest.raises(ValidationError) as excinfo:
            make_submission(**{field: "a" * (maximum + 1)}).full_clean()
        assert field in excinfo.value.message_dict

    def test_email_maximum_length_enforced(self):
        with pytest.raises(ValidationError) as excinfo:
            make_submission(email="a" * 243 + "@example.com").full_clean()  # 255 chars
        assert "email" in excinfo.value.message_dict

    def test_valid_email_boundary_length(self):
        submission = make_submission(email="a" * 242 + "@example.com")  # 254 chars
        submission.full_clean()  # raises nothing

    def test_email_validation_at_model_level(self):
        with pytest.raises(ValidationError):
            make_submission(email="not-an-email").full_clean()

    def test_no_raw_ip_field_exists(self):
        field_names = {field.name for field in ContactSubmission._meta.get_fields()}
        assert "ip" not in field_names
        assert "ip_address" not in field_names
        assert "remote_addr" not in field_names

    def test_ip_hash_field_shape(self):
        field = ContactSubmission._meta.get_field("ip_hash")
        assert field.max_length == 64

    def test_optional_fields_blank(self):
        submission = make_submission(company_description="", current_tools="")
        submission.full_clean()  # raises nothing

    def test_internal_fields_default(self):
        submission = make_submission()
        assert submission.internal_notes == ""
        assert submission.notification_sent is False
        assert submission.notification_sent_at is None
