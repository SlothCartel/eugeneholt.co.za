"""Admin tests.

Phase 1: admin availability/authentication.
Phase 7: ContactSubmissionAdmin configuration — list view, filters, search,
newest-first ordering, read-only protection (including crafted-POST tamper
resistance), editable status/internal_notes, disabled admin creation, and
access control (spec §37, §38).
"""

from datetime import datetime, time, timedelta
from pathlib import Path

import pytest
from django.contrib import admin as django_admin
from django.contrib.auth import get_user_model
from django.urls import reverse
from django.utils import timezone

from contact.admin import ContactSubmissionAdmin
from contact.models import ContactSubmission

User = get_user_model()

TEMPLATES_DIR = Path(__file__).resolve().parents[2] / "templates"

CHANGE_URL_NAME = "admin:contact_contactsubmission_change"
CHANGELIST_URL_NAME = "admin:contact_contactsubmission_changelist"
ADD_URL_NAME = "admin:contact_contactsubmission_add"


@pytest.fixture
def superuser(db):
    return User.objects.create_superuser(
        username="admin", email="admin@example.com", password="test-password-123"
    )


@pytest.fixture
def admin_client(client, superuser):
    client.login(username="admin", password="test-password-123")
    return client


def make_submission(index=1, **overrides):
    """Create a ContactSubmission directly (fixtures only)."""
    defaults = {
        "name": f"Submitter {index}",
        "company": f"Company {index}",
        "email": f"person{index}@example.com",
        "company_description": f"We make thing {index}.",
        "problem": f"Process {index} is manual and slow.",
        "current_tools": f"Spreadsheets {index}.",
        "privacy_notice_version": "2026-09-01",
        "privacy_acknowledged_at": timezone.now(),
        "user_agent": "TestAgent/1.0",
    }
    defaults.update(overrides)
    return ContactSubmission.objects.create(**defaults)


def change_url(submission):
    return reverse(CHANGE_URL_NAME, args=[submission.pk])


# --------------------------------------------------------------------- #
# Registration                                                           #
# --------------------------------------------------------------------- #
@pytest.mark.django_db
class TestRegistration:
    def test_contactsubmission_registered_with_dedicated_modeladmin(self):
        registered = django_admin.site._registry[ContactSubmission]
        assert isinstance(registered, ContactSubmissionAdmin)


# --------------------------------------------------------------------- #
# Access control                                                         #
# --------------------------------------------------------------------- #
@pytest.mark.django_db
class TestAccess:
    def test_anonymous_admin_index_redirects_to_login(self, client):
        response = client.get(reverse("admin:index"))
        assert response.status_code == 302
        assert "/admin/login/" in response.url

    def test_anonymous_changelist_redirects_to_login(self, client):
        response = client.get(reverse(CHANGELIST_URL_NAME))
        assert response.status_code == 302
        assert "/admin/login/" in response.url

    def test_anonymous_change_page_redirects_to_login(self, client):
        submission = make_submission()
        response = client.get(change_url(submission))
        assert response.status_code == 302
        assert "/admin/login/" in response.url

    def test_anonymous_add_page_redirects_to_login(self, client):
        response = client.get(reverse(ADD_URL_NAME))
        assert response.status_code == 302
        assert "/admin/login/" in response.url

    def test_superuser_can_access_changelist(self, admin_client):
        response = admin_client.get(reverse(CHANGELIST_URL_NAME))
        assert response.status_code == 200

    def test_superuser_can_open_a_submission(self, admin_client):
        submission = make_submission()
        response = admin_client.get(change_url(submission))
        assert response.status_code == 200
        content = response.content.decode()
        assert "Submitter 1" in content
        assert "Process 1 is manual and slow." in content


# --------------------------------------------------------------------- #
# Changelist configuration                                               #
# --------------------------------------------------------------------- #
@pytest.mark.django_db
class TestChangelistConfiguration:
    def test_list_display_is_exactly_the_specified_columns(self):
        assert ContactSubmissionAdmin.list_display == (
            "created_at",
            "name",
            "company",
            "email",
            "status",
            "notification_sent",
        )

    def test_list_filter_covers_status_date_and_notification(self):
        assert ContactSubmissionAdmin.list_filter == (
            "status",
            "created_at",
            "notification_sent",
        )

    def test_search_fields_cover_name_company_email_problem(self):
        assert ContactSubmissionAdmin.search_fields == (
            "name",
            "company",
            "email",
            "problem",
        )

    def test_admin_ordering_is_newest_first(self):
        assert ContactSubmissionAdmin.ordering == ("-created_at",)

    def test_changelist_shows_newest_first(self, admin_client):
        old = make_submission(1)
        new = make_submission(2)
        ContactSubmission.objects.filter(pk=old.pk).update(
            created_at=timezone.now() - timedelta(days=30)
        )
        response = admin_client.get(reverse(CHANGELIST_URL_NAME))
        assert response.status_code == 200
        result_list = list(response.context["cl"].result_list)
        assert result_list[0].pk == new.pk
        assert result_list[-1].pk == old.pk

    def test_changelist_does_not_show_enquiry_text(self, admin_client):
        make_submission()
        content = admin_client.get(reverse(CHANGELIST_URL_NAME)).content.decode()
        assert "manual and slow" not in content

    def test_changelist_columns_render(self, admin_client):
        make_submission()
        content = admin_client.get(reverse(CHANGELIST_URL_NAME)).content.decode()
        assert "person1@example.com" in content
        assert "Submitter 1" in content
        assert "Company 1" in content


# --------------------------------------------------------------------- #
# Search                                                                 #
# --------------------------------------------------------------------- #
@pytest.mark.django_db
class TestSearch:
    def test_search_by_name(self, admin_client):
        match = make_submission(1, name="Zelda Quest")
        make_submission(2, name="Other Person")
        response = admin_client.get(reverse(CHANGELIST_URL_NAME), {"q": "Zelda"})
        pks = {obj.pk for obj in response.context["cl"].queryset}
        assert pks == {match.pk}

    def test_search_by_company(self, admin_client):
        match = make_submission(1, company="Acme Engineering")
        make_submission(2, company="Other Company")
        response = admin_client.get(reverse(CHANGELIST_URL_NAME), {"q": "Acme"})
        pks = {obj.pk for obj in response.context["cl"].queryset}
        assert pks == {match.pk}

    def test_search_by_email(self, admin_client):
        match = make_submission(1, email="unique.address@example.com")
        make_submission(2, email="other@example.com")
        response = admin_client.get(reverse(CHANGELIST_URL_NAME), {"q": "unique.address"})
        pks = {obj.pk for obj in response.context["cl"].queryset}
        assert pks == {match.pk}

    def test_search_by_problem_text(self, admin_client):
        match = make_submission(1, problem="Quotations are assembled by hand in spreadsheets.")
        make_submission(2, problem="Nothing relevant here.")
        response = admin_client.get(
            reverse(CHANGELIST_URL_NAME), {"q": "assembled by hand"}
        )
        pks = {obj.pk for obj in response.context["cl"].queryset}
        assert pks == {match.pk}


# --------------------------------------------------------------------- #
# Filters                                                                #
# --------------------------------------------------------------------- #
@pytest.mark.django_db
class TestFilters:
    def test_status_filter(self, admin_client):
        match = make_submission(1, status="replied")
        other = make_submission(2, status="new")
        response = admin_client.get(reverse(CHANGELIST_URL_NAME), {"status__exact": "replied"})
        pks = {obj.pk for obj in response.context["cl"].queryset}
        assert pks == {match.pk}
        assert other.pk not in pks

    def test_notification_filter(self, admin_client):
        match = make_submission(1, notification_sent=True, notification_sent_at=timezone.now())
        other = make_submission(2, notification_sent=False)
        response = admin_client.get(reverse(CHANGELIST_URL_NAME), {"notification_sent__exact": 1})
        pks = {obj.pk for obj in response.context["cl"].queryset}
        assert pks == {match.pk}
        assert other.pk not in pks

    def test_date_filter(self, admin_client):
        now = timezone.now()
        today_start = timezone.make_aware(datetime.combine(now.date(), time.min))
        tomorrow_start = today_start + timedelta(days=1)
        match = make_submission(1)
        other = make_submission(2)
        ContactSubmission.objects.filter(pk=other.pk).update(created_at=now - timedelta(days=10))
        # Same parameter style Django's DateFieldListFilter generates.
        response = admin_client.get(
            reverse(CHANGELIST_URL_NAME),
            {"created_at__gte": str(today_start), "created_at__lt": str(tomorrow_start)},
        )
        pks = {obj.pk for obj in response.context["cl"].queryset}
        assert pks == {match.pk}
        assert other.pk not in pks


# --------------------------------------------------------------------- #
# Read-only protection and editable fields                               #
# --------------------------------------------------------------------- #
ORIGINAL_SNAPSHOT_FIELDS = (
    "name",
    "company",
    "email",
    "company_description",
    "problem",
    "current_tools",
    "created_at",
    "updated_at",
    "privacy_notice_version",
    "privacy_acknowledged_at",
    "ip_hash",
    "user_agent",
    "notification_sent",
    "notification_sent_at",
)

# `updated_at` is auto_now: it is never admin-editable (form-excluded), but it
# legitimately advances on every save, so it is excluded from byte-equality
# snapshots of "originals untouched". Its read-only form status is asserted
# separately.
PROTECTED_UNTOUCHED_FIELDS = tuple(f for f in ORIGINAL_SNAPSHOT_FIELDS if f != "updated_at")


def snapshot(submission):
    return {field: getattr(submission, field) for field in ORIGINAL_SNAPSHOT_FIELDS}


@pytest.mark.django_db
class TestReadOnlyProtection:
    def test_all_immutable_fields_are_readonly(self):
        readonly = set(ContactSubmissionAdmin.readonly_fields)
        for field in ORIGINAL_SNAPSHOT_FIELDS:
            assert field in readonly

    def test_editable_fields_are_not_readonly(self):
        readonly = set(ContactSubmissionAdmin.readonly_fields)
        assert "status" not in readonly
        assert "internal_notes" not in readonly

    def test_change_page_renders_protected_fields_without_inputs(self, admin_client):
        submission = make_submission()
        content = admin_client.get(change_url(submission)).content.decode()
        for field in ORIGINAL_SNAPSHOT_FIELDS:
            assert f'name="{field}"' not in content
        assert 'name="status"' in content
        assert 'name="internal_notes"' in content

    def test_detail_page_shows_metadata(self, admin_client):
        submission = make_submission(
            ip_hash="a" * 64,
            privacy_notice_version="2026-09-01",
            notification_sent=True,
            notification_sent_at=timezone.now(),
        )
        content = admin_client.get(change_url(submission)).content.decode()
        assert "a" * 64 in content  # ip_hash visible read-only
        assert "2026-09-01" in content  # privacy_notice_version
        assert "TestAgent/1.0" in content  # user_agent

    def test_crafted_post_cannot_overwrite_protected_data(self, admin_client):
        submission = make_submission()
        before = snapshot(submission)
        response = admin_client.post(
            change_url(submission),
            {
                # Tampered protected values — must be discarded entirely.
                "name": "HACKED NAME",
                "company": "HACKED COMPANY",
                "email": "hacked@evil.example",
                "company_description": "HACKED DESCRIPTION",
                "problem": "HACKED PROBLEM",
                "current_tools": "HACKED TOOLS",
                "privacy_notice_version": "HACKED",
                "ip_hash": "f" * 64,
                "user_agent": "HACKED AGENT",
                "notification_sent": "on",
                # Legitimate operational edits.
                "status": "reviewed",
                "internal_notes": "Called the client back.",
            },
            follow=True,
        )
        assert response.status_code == 200
        submission.refresh_from_db()
        after = snapshot(submission)
        # Every protected original field is byte-identical.
        for field in PROTECTED_UNTOUCHED_FIELDS:
            assert after[field] == before[field], field
        # updated_at advances only via auto_now (never admin-settable).
        assert after["updated_at"] >= before["updated_at"]
        # Only the intended operational fields changed.
        assert submission.status == "reviewed"
        assert submission.internal_notes == "Called the client back."

    def test_crafted_post_with_no_operational_fields_changes_nothing(self, admin_client):
        submission = make_submission()
        before = snapshot(submission)
        # No status/internal_notes supplied: the change form is invalid, so
        # nothing is saved at all.
        admin_client.post(
            change_url(submission),
            {
                "name": "HACKED NAME",
                "problem": "HACKED PROBLEM",
                "notification_sent": "on",
            },
        )
        submission.refresh_from_db()
        after = snapshot(submission)
        for field in ORIGINAL_SNAPSHOT_FIELDS:
            assert after[field] == before[field], field


@pytest.mark.django_db
class TestEditableFields:
    def test_status_can_be_updated(self, admin_client):
        submission = make_submission(status="new")
        admin_client.post(change_url(submission), {"status": "qualified"})
        submission.refresh_from_db()
        assert submission.status == "qualified"

    def test_internal_notes_can_be_recorded(self, admin_client):
        submission = make_submission(status="new")
        admin_client.post(
            change_url(submission), {"status": "new", "internal_notes": "Strong fit for phase one."}
        )
        submission.refresh_from_db()
        assert submission.status == "new"
        assert submission.internal_notes == "Strong fit for phase one."

    def test_status_and_notes_update_together(self, admin_client):
        submission = make_submission(status="new", internal_notes="")
        admin_client.post(
            change_url(submission),
            {"status": "replied", "internal_notes": "Sent proposal 2026-09-07."},
        )
        submission.refresh_from_db()
        assert submission.status == "replied"
        assert submission.internal_notes == "Sent proposal 2026-09-07."

    def test_operational_edits_leave_originals_untouched(self, admin_client):
        submission = make_submission(status="new")
        before = snapshot(submission)
        admin_client.post(change_url(submission), {"status": "closed", "internal_notes": "Closed."})
        submission.refresh_from_db()
        for field in PROTECTED_UNTOUCHED_FIELDS:
            assert getattr(submission, field) == before[field], field


# --------------------------------------------------------------------- #
# Add behaviour                                                          #
# --------------------------------------------------------------------- #
@pytest.mark.django_db
class TestAddBehaviour:
    def test_has_add_permission_is_false(self, rf, superuser):
        assert ContactSubmissionAdmin(ContactSubmission, django_admin.site).has_add_permission(rf) is False

    def test_admin_add_page_is_denied(self, admin_client):
        response = admin_client.get(reverse(ADD_URL_NAME))
        assert response.status_code == 403

    def test_crafted_add_post_creates_nothing(self, admin_client):
        response = admin_client.post(
            reverse(ADD_URL_NAME),
            {"name": "Forged", "company": "Forged", "email": "forged@example.com", "problem": "Forged"},
        )
        assert response.status_code == 403
        assert ContactSubmission.objects.count() == 0


# --------------------------------------------------------------------- #
# Public non-regression: no admin link in public navigation               #
# --------------------------------------------------------------------- #
class TestNoAdminLinkInPublicNavigation:
    def test_no_template_contains_an_admin_link(self):
        templates = list(TEMPLATES_DIR.rglob("*.html"))
        assert templates, "template directory must not be empty"
        offenders = [
            str(path) for path in templates if "/admin" in path.read_text(encoding="utf-8")
        ]
        assert offenders == []
