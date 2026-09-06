from django.urls import path

from . import views

app_name = "core"

urlpatterns = [
    path("", views.home, name="home"),
    path("services/", views.services, name="services"),
    path("work/", views.work, name="work"),
    # Canonical case-study routes (Phase 3 placeholders, Phase 5 content).
    path(
        "work/engineering-document-workflow-system/",
        views.case_study_placeholder("Engineering Document & Workflow System"),
        name="case-study-engineering-document",
    ),
    path(
        "work/sales-engineering-platform/",
        views.case_study_placeholder("Sales & Engineering Platform"),
        name="case-study-sales-engineering",
    ),
    path("privacy/", views.privacy, name="privacy"),
]
