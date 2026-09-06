"""Phase 9 retention purge tests (spec §59).

Eligibility: closed/non-client submissions (status `not_a_fit` or `closed`)
older than 12 months. Converted records are never deleted automatically;
pipeline statuses (new/reviewed/replied/qualified) are preserved for manual
review; recent records are preserved; dry-run modifies nothing.
"""

import contextlib
import io
from datetime import timedelta

import pytest
from django.core.management import call_command
from django.utils import timezone

from contact.models import ContactSubmission

pytestmark = pytest.mark.django_db

COMMAND = "purge_old_contact_submissions"


def make_submission(name, status, age_days, **extra):
    """Create a submission backdated to `age_days` ago (bypassing auto_now_add)."""
    submission = ContactSubmission(
        name=name,
        company=f"{name} Co",
        email=f"{name.lower().replace(' ', '.')}@example.com",
        problem="Describe the process that needs improving.",
        privacy_notice_version="2026-09-01",
        privacy_acknowledged_at=timezone.now(),
        status=status,
        **extra,
    )
    submission.save()
    ContactSubmission.objects.filter(pk=submission.pk).update(
        created_at=timezone.now() - timedelta(days=age_days),
    )
    submission.refresh_from_db()
    return submission


def run_command(*args):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        call_command(COMMAND, *args, stdout=out)
    return out.getvalue()


@pytest.fixture
def mixed_dataset():
    return {
        "old_not_a_fit": make_submission("Old Not Fit", "not_a_fit", 400),
        "old_closed": make_submission("Old Closed", "closed", 370),
        "old_converted": make_submission("Old Converted", "converted", 400),
        "old_new": make_submission("Old New", "new", 400),
        "old_reviewed": make_submission("Old Reviewed", "reviewed", 400),
        "old_replied": make_submission("Old Replied", "replied", 380),
        "old_qualified": make_submission("Old Qualified", "qualified", 400),
        "recent_closed": make_submission("Recent Closed", "closed", 30),
        "recent_not_a_fit": make_submission("Recent Not Fit", "not_a_fit", 200),
    }


class TestDryRun:
    def test_reports_expected_count_without_deleting(self, mixed_dataset):
        output = run_command("--dry-run")
        assert "2 submission(s) would be deleted" in output
        assert "No data was modified" in output
        # Nothing was deleted.
        assert ContactSubmission.objects.count() == 9

    def test_dry_run_repeated_safe(self, mixed_dataset):
        run_command("--dry-run")
        output = run_command("--dry-run")
        assert "2 submission(s) would be deleted" in output
        assert ContactSubmission.objects.count() == 9

    def test_dry_run_output_contains_no_personal_content(self, mixed_dataset):
        output = run_command("--dry-run")
        for fragment in (
            "Old Not Fit",
            "Old Closed",
            "Acme",
            "@example.com",
            "Describe the process",
        ):
            assert fragment not in output


class TestActualPurge:
    def test_deletes_only_eligible_old_closed_non_client(self, mixed_dataset):
        output = run_command()
        assert "Deleted 2 submission(s)" in output
        assert ContactSubmission.objects.count() == 7
        remaining_ids = set(ContactSubmission.objects.values_list("pk", flat=True))
        for key in ("old_converted", "old_new", "old_reviewed", "old_replied",
                    "old_qualified", "recent_closed", "recent_not_a_fit"):
            assert mixed_dataset[key].pk in remaining_ids
        assert mixed_dataset["old_not_a_fit"].pk not in remaining_ids
        assert mixed_dataset["old_closed"].pk not in remaining_ids

    def test_converted_records_preserved(self, mixed_dataset):
        run_command()
        assert ContactSubmission.objects.filter(pk=mixed_dataset["old_converted"].pk).exists()

    def test_recent_records_preserved(self, mixed_dataset):
        run_command()
        assert ContactSubmission.objects.filter(pk=mixed_dataset["recent_closed"].pk).exists()
        assert ContactSubmission.objects.filter(pk=mixed_dataset["recent_not_a_fit"].pk).exists()

    def test_pipeline_statuses_preserved(self, mixed_dataset):
        run_command()
        for key in ("old_new", "old_reviewed", "old_replied", "old_qualified"):
            assert ContactSubmission.objects.filter(pk=mixed_dataset[key].pk).exists()

    def test_repeat_execution_safe(self, mixed_dataset):
        run_command()
        assert ContactSubmission.objects.count() == 7
        output = run_command()
        assert "No eligible submissions" in output
        assert ContactSubmission.objects.count() == 7

    def test_actual_output_contains_no_personal_content(self, mixed_dataset):
        output = run_command()
        for fragment in ("Old Not Fit", "Old Closed", "@example.com", "Describe the process"):
            assert fragment not in output

    def test_empty_database_no_error(self):
        output = run_command()
        assert "No eligible submissions" in output
        assert ContactSubmission.objects.count() == 0

    def test_retention_boundary(self):
        """Records just older than the cutoff are eligible; just newer are not."""
        older = make_submission("Boundary Older", "closed", 366)
        newer = make_submission("Boundary Newer", "closed", 364)
        run_command()
        assert not ContactSubmission.objects.filter(pk=older.pk).exists()
        assert ContactSubmission.objects.filter(pk=newer.pk).exists()


class TestLogPrivacy:
    def test_no_raw_ips_or_names_in_logs(self, mixed_dataset, caplog):
        import logging

        with caplog.at_level(logging.WARNING):
            run_command()
        for record in caplog.records:
            message = record.getMessage()
            assert "Old" not in message
            assert "@" not in message
