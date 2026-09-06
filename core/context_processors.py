"""Site-wide template context. Extended with navigation data in Phase 2 and
with the Phase 10 metadata architecture (canonical origin, per-page meta,
Open Graph image URL and global JSON-LD).
"""

from django.conf import settings

from . import seo


def site(request):
    """Site-wide template context.

    Metadata resolution is driven by the resolved URL name so templates never
    hard-code metadata literals:

    - ``meta``: title/description for the current indexable page (None on
      non-indexable pages such as contact success and error pages).
    - ``CANONICAL_URL``: configured apex origin + exact request path — the
      request Host is never trusted for metadata.
    - ``JSON_LD``: global Person + ProfessionalService structured data.
    """
    meta = None
    match = getattr(request, "resolver_match", None)
    if match is not None:
        slug = match.kwargs.get("slug")
        if slug is not None:
            from core.views import (
                CASE_STUDIES_BY_SLUG,  # noqa: PLC0415  (avoid import cycle at module load)
            )

            study = CASE_STUDIES_BY_SLUG.get(slug)
            if study is not None:
                meta = seo.case_study_meta(study)
        elif match.url_name:
            meta = seo.PAGE_META.get(match.url_name)

    return {
        "SITE_NAME": seo.SITE_NAME,
        "SITE_TAGLINE": seo.SITE_TAGLINE,
        "SITE_ORIGIN": settings.SITE_ORIGIN,
        "CANONICAL_URL": seo.canonical_url(request.path),
        "OG_IMAGE_URL": seo.og_image_url(),
        "JSON_LD": seo.JSON_LD,
        "meta": meta,
    }
