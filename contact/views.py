"""Contact enquiry workflow (Phase 6, spec §27–§33).

Post/Redirect/Get: a valid POST persists exactly one ContactSubmission and
redirects to /contact/thanks/; an invalid POST re-renders the same page with
field-level errors and preserved values. ntfy notification is Phase 8 and is
not attempted here — the database is the source of truth and submission
success never depends on notification delivery.

No raw form payloads or raw IP addresses are logged (none are logged at all).
"""

from django.conf import settings
from django.shortcuts import redirect, render
from django.utils import timezone
from django.views.decorators.http import require_GET

from .forms import ContactForm
from .models import ContactSubmission
from .services import hash_ip


def contact(request):
    """Contact page and enquiry form (spec §27–§29)."""
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            submission = ContactSubmission(
                name=form.cleaned_data["name"],
                company=form.cleaned_data["company"],
                email=form.cleaned_data["email"],
                company_description=form.cleaned_data["company_description"],
                problem=form.cleaned_data["problem"],
                current_tools=form.cleaned_data["current_tools"],
                user_agent=request.headers.get("User-Agent", ""),
                privacy_notice_version=settings.PRIVACY_NOTICE_VERSION,
                privacy_acknowledged_at=timezone.now(),
            )
            # Salted one-way hash only — the raw IP address is never stored
            # (spec §33). REMOTE_ADDR is used directly; forwarded headers are
            # not trusted until the production proxy chain is configured and
            # reviewed (Phase 16).
            client_ip = request.META.get("REMOTE_ADDR", "")
            if client_ip:
                submission.ip_hash = hash_ip(client_ip)
            submission.save()
            # Post/Redirect/Get: refreshing the success page cannot resubmit.
            return redirect("contact:thanks")
    else:
        form = ContactForm()
    return render(request, "contact/contact.html", {"form": form})


@require_GET
def thanks(request):
    """Success page (spec §30).

    GET-only (inappropriate methods are rejected with 405), performs no
    writes, and displays no submitted personal data, so refreshing is safe
    and cannot create or modify enquiry records.
    """
    return render(request, "contact/thanks.html")
