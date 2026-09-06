"""ContactSubmission admin (Phase 7, spec §37).

The admin is a private lead-management interface only. Original submitted
enquiry content is immutable through the admin: every field except `status`
and `internal_notes` is listed in `readonly_fields`, which Django enforces
server-side at save time (a crafted POST containing tampered protected values
is discarded, not merely hidden in the UI).

Additions are disabled (`has_add_permission` returns False): a
ContactSubmission represents an original public enquiry with submission
metadata (ip_hash, user_agent, privacy acknowledgement) that cannot be
legitimately fabricated through the admin. Deletion keeps Django's normal
behaviour; any retention/purge policy belongs to Phase 9. Notification
fields are exposed read-only only — Phase 8 sets them programmatically.
"""

from django.contrib import admin

from .models import ContactSubmission


@admin.register(ContactSubmission)
class ContactSubmissionAdmin(admin.ModelAdmin):
    """Lead-management interface for contact enquiries (spec §37)."""

    # Changelist: exactly the spec §37 columns, newest first. No enquiry text
    # and no metadata in the list view; no raw IP exists to display.
    list_display = (
        "created_at",
        "name",
        "company",
        "email",
        "status",
        "notification_sent",
    )
    ordering = ("-created_at",)

    # Django-native filters: status facets, date drill-down, delivery flag.
    list_filter = ("status", "created_at", "notification_sent")

    # Spec §37 search: name, company, email, problem text.
    search_fields = ("name", "company", "email", "problem")

    # Original submitted content, timestamps, privacy/abuse metadata and
    # notification state are immutable through the admin (spec §37 "Data
    # safety"). Only status and internal_notes are editable.
    readonly_fields = (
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

    fieldsets = (
        ("Enquiry", {"fields": ("name", "company", "email", "company_description", "problem", "current_tools")}),
        (
            "Submission metadata",
            {
                "fields": (
                    "created_at",
                    "updated_at",
                    "privacy_notice_version",
                    "privacy_acknowledged_at",
                    "ip_hash",
                    "user_agent",
                )
            },
        ),
        ("Lead management", {"fields": ("status", "internal_notes")}),
        ("Notification metadata", {"fields": ("notification_sent", "notification_sent_at")}),
    )

    def has_add_permission(self, request):
        """Admin-created submissions are not permitted.

        A ContactSubmission is an original public enquiry; adding one through
        the admin would fabricate enquiry content and submission metadata
        (IP hash, user agent, privacy acknowledgement). Submissions are
        created exclusively by the public contact form.
        """
        return False
