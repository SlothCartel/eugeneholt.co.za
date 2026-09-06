"""Root URL configuration for eugeneholt.co.za."""

from django.conf import settings
from django.contrib import admin
from django.urls import include, path

from core.views import page_not_found, server_error

urlpatterns = [
    path(
        settings.ADMIN_URL,
        admin.site.urls,
    ),
    path("", include("core.urls")),
    path("contact/", include("contact.urls")),
]

# Phase 10 (spec §53): real custom error pages. Without these handlers
# Django would never use templates/errors/*.html.
handler404 = page_not_found
handler500 = server_error
