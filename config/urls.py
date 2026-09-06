"""Root URL configuration for eugeneholt.co.za."""

import os

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path(
        os.environ.get("ADMIN_URL", "admin/"),
        admin.site.urls,
    ),
    path("", include("core.urls")),
    path("contact/", include("contact.urls")),
]
