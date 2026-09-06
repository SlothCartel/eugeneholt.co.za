"""Contact enquiry workflow (Phase 6, spec §27–§33; Phase 9 anti-spam, §61).

Post/Redirect/Get: a valid POST persists exactly one ContactSubmission and
redirects to /contact/thanks/; an invalid POST re-renders the same page with
field-level errors and preserved values.

Phase 9 anti-spam (spec §61) runs server-side on every POST, in this fixed
order: rate limits → honeypot → signed form token → minimum completion time
→ normal form validation. Every rejection renders the form with a
plain-language non-field error — no rejected request creates an enquiry and
no normal rejection returns a server error. Exactly one ContactAttempt row
is recorded per POST (see contact.antispam); blocked requests never set it
successful.

ntfy notification remains Phase 8 and is not attempted here — the database
is the source of truth and submission success never depends on notification
delivery. No raw form payloads or raw IP addresses are logged.
"""

import logging

from django.conf import settings
from django.shortcuts import redirect, render
from django.utils import timezone
from django.views.decorators.http import require_GET

from . import antispam
from .forms import ContactForm
from .models import ContactSubmission

logger = logging.getLogger(__name__)


def contact(request):
    """Contact page and enquiry form (spec §27–§29, §61)."""
    if request.method == "POST":
        ip_hash = antispam._client_ip_hash(request)

        # Rate limits first: they protect the whole endpoint and are the
        # cheapest check. Counts precede this POST's own ledger row, so
        # thresholds are exact (attempts 1–15 ok / 16th blocked; successes
        # 1–5 ok / 6th blocked).
        rejection = antispam.check_rate_limits(ip_hash)
        if rejection:
            antispam.record_attempt(ip_hash, successful=False)
            antispam.log_rejection(rejection.category, ip_hash)
            return _render_rejected(request, rejection, None)

        # Every POST is recorded (rejected attempts count toward the limit).
        antispam.prune_expired_attempts()
        attempt = antispam.record_attempt(ip_hash, successful=False)

        rejection = antispam.check_honeypot(request.POST)
        if rejection is None:
            rejection = antispam.check_form_token(request.POST, request)
        if rejection:
            antispam.log_rejection(rejection.category, ip_hash)
            return _render_rejected(request, rejection, request.POST.get(antispam.TOKEN_FIELD, ""))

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
                submission.ip_hash = antispam._client_ip_hash(request)
            submission.save()
            # Mark this POST's ledger row successful (counts toward the
            # successful-submission limit and as an attempt).
            antispam.mark_attempt_successful(attempt)
            # Post/Redirect/Get: refreshing the success page cannot resubmit.
            return redirect("contact:thanks")
        # Ordinary validation errors: field-level errors, values preserved
        # (unchanged Phase 6 behaviour); the original signed token is kept so
        # the user can correct and resubmit without a reload.
        return render(
            request,
            "contact/contact.html",
            {
                "form": form,
                "form_token": request.POST.get(antispam.TOKEN_FIELD, ""),
            },
        )

    form = ContactForm()
    return render(
        request,
        "contact/contact.html",
        {"form": form, "form_token": antispam.mint_form_token(request)},
    )


def _render_rejected(request, rejection, form_token):
    """Render the form with a rejection message and preserved values.

    Never creates a submission, never returns a server error, and discloses
    no anti-spam internals beyond the plain-language recovery message.
    Rate-limit rejections use 429 so proxy/CDN controls (Phase 16) can act on
    them; all other anti-spam rejections render normally with 200.
    """
    status = 429 if rejection.category in (
        antispam.RATE_LIMIT_ATTEMPTS,
        antispam.RATE_LIMIT_SUCCESSFUL,
    ) else 200
    form = ContactForm(request.POST) if request.method == "POST" else ContactForm()
    form.add_error(None, rejection.message)
    return render(
        request,
        "contact/contact.html",
        {"form": form, "form_token": form_token or ""},
        status=status,
    )


@require_GET
def thanks(request):
    """Success page (spec §30).

    GET-only (inappropriate methods are rejected with 405), performs no
    writes, and displays no submitted personal data, so refreshing is safe
    and cannot create or modify enquiry records.
    """
    return render(request, "contact/thanks.html")
