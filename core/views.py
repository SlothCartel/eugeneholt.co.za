"""Placeholder views for Phase 1.

Final page content and design are implemented in later phases; these views
exist to establish the route structure and return 200.
"""

from django.shortcuts import render


def home(request):
    """Placeholder home view (final content is Phase 3).

    `caps` supplies demo capability strings so the Phase 2 case-study-card
    component is exercised on the placeholder page.
    """
    return render(request, "core/home.html", {"caps": ["Workflow", "Reporting"]})


def services(request):
    return render(request, "core/services.html")


def work(request):
    return render(request, "core/work.html")


def privacy(request):
    return render(request, "core/privacy.html")
