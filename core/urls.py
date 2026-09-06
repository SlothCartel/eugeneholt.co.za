from django.urls import path

from . import views

app_name = "core"

urlpatterns = [
    path("", views.home, name="home"),
    path("services/", views.services, name="services"),
    path("work/", views.work, name="work"),
    # Canonical case-study routes (Phase 5 content; URLs/names from Phase 3).
    path(
        "work/engineering-document-workflow-system/",
        views.case_study,
        kwargs={"slug": "engineering-document-workflow-system"},
        name="case-study-engineering-document",
    ),
    path(
        "work/sales-engineering-platform/",
        views.case_study,
        kwargs={"slug": "sales-engineering-platform"},
        name="case-study-sales-engineering",
    ),
    path("privacy/", views.privacy, name="privacy"),
    # Phase 10 (spec §53): sitemap and robots.
    path("sitemap.xml", views.sitemap, name="sitemap"),
    path("robots.txt", views.robots, name="robots"),
]
