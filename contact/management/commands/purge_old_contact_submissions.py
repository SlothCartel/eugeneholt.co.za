"""Retention purge management command (Phase 9, spec §59).

Deletes contact submissions that are both:

* older than the retention cutoff (12 months, ``CONTACT_RETENTION_DAYS``), and
* in a definitively closed/non-client status.

Eligibility interpretation (documented in planning/phase9_complete.md): only
``not_a_fit`` and ``closed`` unambiguously satisfy "closed/non-client".
``Converted`` records relate to an established client relationship and are
never deleted automatically (spec §59). Pipeline statuses (``new``,
``reviewed``, ``replied``, ``qualified``) may still become clients and are
preserved for manual admin review — old age alone never triggers deletion.

The command is safe to repeat (idempotent), supports ``--dry-run``, and its
output and logs contain counts and statuses only — never names, companies,
email addresses or enquiry text (spec §62 privacy rules).

Scheduling (cron/systemd timer) is deliberately deferred to production
deployment work; no scheduler is configured by this phase.
"""

from datetime import timedelta

from django.conf import settings
from django.core.management.base import BaseCommand
from django.utils import timezone

from contact.models import ContactSubmission, SubmissionStatus

# Statuses that definitively do not (and did not) lead to a client
# relationship — the "closed/non-client" rule from spec §59.
ELIGIBLE_STATUSES = (
    SubmissionStatus.NOT_A_FIT,
    SubmissionStatus.CLOSED,
)


class Command(BaseCommand):
    help = (
        "Delete closed/non-client contact submissions older than the retention "
        "period (12 months). Converted records are never deleted automatically."
    )

    def add_arguments(self, parser):
        parser.add_argument(
            "--dry-run",
            action="store_true",
            help="Report what would be deleted without modifying any data.",
        )

    def handle(self, *args, **options):
        dry_run = options["dry_run"]
        cutoff = timezone.now() - timedelta(days=settings.CONTACT_RETENTION_DAYS)

        eligible = ContactSubmission.objects.filter(
            status__in=ELIGIBLE_STATUSES,
            created_at__lt=cutoff,
        )
        count = eligible.count()

        if dry_run:
            status_labels = ", ".join(str(status.label) for status in ELIGIBLE_STATUSES)
            self.stdout.write(
                f"Dry run: {count} submission(s) would be deleted "
                f"(status in {status_labels}, "
                f"created before {cutoff:%Y-%m-%d}). No data was modified."
            )
            return

        if count == 0:
            self.stdout.write("No eligible submissions to delete. Nothing was changed.")
            return

        deleted, _ = eligible.delete()
        self.stdout.write(f"Deleted {count} submission(s).")

        # Log the deletion event with counts only — never enquiry content
        # (spec §62: do not log full contact messages or personal data).
        self.stdout.write(
            f"Retention purge complete: {deleted} ContactSubmission row(s) removed.",
        )
