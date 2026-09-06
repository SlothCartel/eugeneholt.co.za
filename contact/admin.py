"""Minimal model registration only (Phase 6): makes ContactSubmission visible
for development inspection of saved enquiries. Admin customisation (list view,
filters, search, read-only enforcement) is implemented in Phase 7."""

from django.contrib import admin

from .models import ContactSubmission

admin.site.register(ContactSubmission)
