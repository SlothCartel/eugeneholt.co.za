"""Placeholder contact view for Phase 1.

The contact form, ContactSubmission model and enquiry workflow are implemented
in Phase 6; this view exists to establish the route and return 200.
"""

from django.shortcuts import render


def contact(request):
    return render(request, "contact/contact.html")
