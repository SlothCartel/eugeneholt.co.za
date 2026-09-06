"""Phase 10 metadata architecture (spec §51–§54).

Single source of truth for every public-facing metadata value:

- page titles / meta descriptions (all derived from approved page copy)
- the sitemap URL list
- robots.txt content
- global JSON-LD structured data (Person + ProfessionalService)

Nothing here invents identity facts: name, job title, country, domain and
service categories all come from approved, publicly visible content. There
is no telephone number, address, social profile, client name, review or
rating anywhere in this module — by design.

Page metadata is resolved per request by URL name in
core.context_processors, so templates never duplicate metadata literals.
"""

import json

from django.conf import settings

SITE_NAME = "Eugene Holt"
SITE_TAGLINE = "Software Engineer"

# Static indexable public pages, keyed by URL name. Titles follow spec §51
# verbatim where the spec defines them; descriptions are derived from the
# approved page copy only.
PAGE_META = {
    "home": {
        "title": f"Custom Business Software & Automation | {SITE_NAME}",
        # Spec §51 homepage description, verbatim.
        "description": (
            "Custom business systems, technical software and workflow automation "
            "for businesses that have outgrown spreadsheets, manual processes and "
            "generic tools."
        ),
    },
    "services": {
        "title": f"Custom Software Development Services | {SITE_NAME}",
        "description": (
            "Custom business systems, process and workflow automation, technical "
            "software and existing system improvement — built around the way your "
            "business operates, starting from a free initial consultation."
        ),
    },
    "work": {
        "title": f"Selected Software Engineering Work | {SITE_NAME}",
        "description": (
            "Selected case studies of bespoke engineering and business software: "
            "the operational problem, the solution and my involvement across "
            "design, development, deployment and production support."
        ),
    },
    "contact": {
        "title": f"Free Software Consultation | {SITE_NAME}",
        "description": (
            "A free initial consultation of up to one hour to understand the "
            "process you want to improve and determine whether custom software "
            "is the right approach."
        ),
    },
    "privacy": {
        "title": f"Privacy Policy | {SITE_NAME}",
        "description": (
            "How enquiries submitted through this website are stored, retained "
            "and protected, and what personal information this website does and "
            "does not process."
        ),
    },
}

# Case-study descriptions reuse the approved public summaries verbatim; the
# case-study titles keep their established "… | Eugene Holt" form. Contact
# success, error pages and admin are deliberately absent: they must not be
# indexed and receive noindex handling instead (see core.middleware and the
# error/thanks templates).


def case_study_meta(study: dict) -> dict:
    """Title/description for a case-study page, derived from approved copy."""
    return {
        "title": f"{study['title']} | {SITE_NAME}",
        "description": study["summary"],
    }


def canonical_url(path: str) -> str:
    """Absolute canonical URL for an exact public path (apex HTTPS origin)."""
    return f"{settings.SITE_ORIGIN}{path}"


def og_image_url() -> str:
    """Absolute URL of the site's single Open Graph image (1200 × 630)."""
    return f"{settings.SITE_ORIGIN}/static/images/og-image.png"


# Sitemap (spec §53): the intended indexable public pages, in navigation
# order. No lastmod dates are emitted (no real change-tracking exists, and
# fake dates are forbidden). Future case studies are one additional entry —
# matching the existing dict-driven content pattern (spec §26).
SITEMAP_PATHS = [
    "/",
    "/services/",
    "/work/",
    "/work/engineering-document-workflow-system/",
    "/work/sales-engineering-platform/",
    "/contact/",
    "/privacy/",
]

ROBOTS_TXT = (
    "User-agent: *\n"
    "Allow: /\n"
    "\n"
    f"Sitemap: {settings.SITE_ORIGIN}/sitemap.xml\n"
)

# ---------------------------------------------------------------------------
# JSON-LD (spec §52). Both entities are global (rendered in base.html for
# every page): the site is a single-person professional service, and every
# supported fact (name, site URL, job title, country, service categories) is
# identical site-wide — page-specific JSON-LD would only duplicate them.
# ---------------------------------------------------------------------------

_PERSON_ID = "@person"
_SERVICE_CATEGORIES = [
    "Custom Business Systems",
    "Process & Workflow Automation",
    "Technical & Engineering Software",
    "Existing System Improvement",
]


def structured_data() -> dict:
    """Global JSON-LD graph: Person + ProfessionalService, supported facts only."""
    origin = settings.SITE_ORIGIN
    person = {
        "@type": "Person",
        "@id": f"{origin}/#person",
        "name": SITE_NAME,
        "url": f"{origin}/",
        "jobTitle": "Software Engineer",
        "address": {"@type": "PostalAddress", "addressCountry": "ZA"},
    }
    service = {
        "@type": "ProfessionalService",
        "@id": f"{origin}/#service",
        "name": SITE_NAME,
        "url": f"{origin}/",
        "description": (
            "Custom business systems, process and workflow automation and "
            "technical software, designed and built by Eugene Holt, Software "
            "Engineer, South Africa."
        ),
        "areaServed": {"@type": "Country", "name": "South Africa"},
        "founder": {"@id": f"{origin}/#person"},
        "hasOfferCatalog": {
            "@type": "OfferCatalog",
            "name": "Services",
            "itemListElement": [
                {
                    "@type": "Offer",
                    "itemOffered": {"@type": "Service", "name": category},
                }
                for category in _SERVICE_CATEGORIES
            ],
        },
    }
    return {"@context": "https://schema.org", "@graph": [person, service]}


# Serialised once at import: deterministic key order, safe for a `|safe`
# render into a single <script type="application/ld+json"> in base.html.
JSON_LD = json.dumps(structured_data(), separators=(",", ":"))
