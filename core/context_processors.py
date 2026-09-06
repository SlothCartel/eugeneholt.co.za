def site(request):
    """Site-wide template context. Extended with navigation data in Phase 2."""
    return {
        "SITE_NAME": "Eugene Holt",
        "SITE_TAGLINE": "Software Engineer",
    }
