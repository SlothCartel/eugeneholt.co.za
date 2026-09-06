"""Views for the core app.

Homepage context (Phase 3), services-page context (Phase 4) and the
Selected Work / case-study context (Phase 5) hold the final approved spec
copy as structured data so templates loop over reusable components.
"""

from datetime import datetime
from xml.sax.saxutils import escape

from django.conf import settings
from django.http import Http404, HttpResponse
from django.shortcuts import render

from . import seo

# Free initial consultation body (spec §11).
CONSULTATION_PARAGRAPHS = [
    "You do not need to arrive with a technical specification.",
    "I offer a free initial consultation of up to one hour to understand how the current process works, where the problems are and whether custom software would genuinely benefit your business.",
    "If an existing product or a simpler approach already solves the problem well, I will tell you.",
]

# Services overview cards (spec §10). Links target the Phase 4 anchors.
SERVICES = [
    {
        "number": "01",
        "label": "BUSINESS SYSTEMS",
        "title": "Custom Business Systems",
        "description": "Purpose-built internal software for managing the processes, information and workflows that are specific to your business.",
        "href": "/services/#business-systems",
    },
    {
        "number": "02",
        "label": "AUTOMATION",
        "title": "Process Automation",
        "description": "Replace repetitive administration, manual hand-offs and document-heavy workflows with reliable automated processes.",
        "href": "/services/#automation",
    },
    {
        "number": "03",
        "label": "TECHNICAL SOFTWARE",
        "title": "Technical Software",
        "description": "Turn calculations, technical rules, product logic and specialised workflows into software your team can use consistently.",
        "href": "/services/#technical-software",
    },
    {
        "number": "04",
        "label": "EXISTING SYSTEMS",
        "title": "Existing System Improvement",
        "description": "Extend, modernise or stabilise custom systems that already form part of your operation.",
        "href": "/services/#existing-systems",
    },
]

# How I Work stages (spec §12).
PROCESS_STAGES = [
    {
        "number": "01",
        "title": "Understand",
        "description": "We start with the current process, the people involved, the pain points and what a successful outcome would look like.",
    },
    {
        "number": "02",
        "title": "Evaluate",
        "description": "I assess whether custom development is justified and whether an existing product or simpler solution would make more sense.",
    },
    {
        "number": "03",
        "title": "Design",
        "description": "If custom software is appropriate, I translate the requirements into a clear technical approach, scope and implementation plan.",
    },
    {
        "number": "04",
        "title": "Build",
        "description": "The system is developed iteratively, with working functionality reviewed throughout the process rather than only at the end.",
    },
    {
        "number": "05",
        "title": "Deploy & Support",
        "description": "I handle production deployment and can continue maintaining, supporting and improving the system after launch.",
    },
]

# Selected Work preview (spec §13). Canonical Phase 5 destinations.
CASE_STUDIES = [
    {
        "category": "ENGINEERING / INTERNAL SYSTEM",
        "title": "Engineering Document & Workflow System",
        "summary": "A centralised internal platform for managing engineering projects, document workflows, approvals, generated outputs and operational records.",
        "capabilities": ["Project workflows", "Document generation", "Approvals", "Audit history"],
        "href": "/work/engineering-document-workflow-system/",
    },
    {
        "category": "ENGINEERING / SALES PLATFORM",
        "title": "Sales & Engineering Platform",
        "summary": "A bespoke platform combining project management, technical product selection, pricing logic, automated documentation and controlled customer-facing workflows.",
        "capabilities": ["Product selection", "Pricing", "Reporting", "Customer workflows"],
        "href": "/work/sales-engineering-platform/",
    },
]

# About biography (spec §14).
ABOUT_PARAGRAPHS = [
    "I'm Eugene Holt, a software engineer based in South Africa.",
    "I work on custom business systems from the initial requirements and architecture through development, deployment and ongoing production support.",
    "My background is strongest in engineering and technical business software, where the challenge is often less about building another application and more about understanding complicated processes well enough to improve them.",
    "I hold a BSc in Information Technology and work professionally on production systems used by engineering businesses and their clients.",
]


def home(request):
    """Homepage (spec §9–§15)."""
    return render(
        request,
        "core/home.html",
        {
            "services": SERVICES,
            "consultation_paragraphs": CONSULTATION_PARAGRAPHS,
            "stages": PROCESS_STAGES,
            "case_studies": CASE_STUDIES,
            "about_paragraphs": ABOUT_PARAGRAPHS,
        },
    )


def services(request):
    """Services page (spec §16–§22)."""
    return render(request, "core/services.html", {"page": SERVICES_PAGE})


# Services page (spec §16–§22). All copy below is the final approved spec
# copy, verbatim.
SERVICES_PAGE = {
    "hero": {
        "eyebrow": "SERVICES",
        "heading": "Software designed around the way your business operates.",
        "paragraphs": [
            "I help businesses replace inefficient manual processes, unsuitable generic tools and fragmented workflows with software built around their actual requirements.",
            "The starting point is always the business problem. The technology comes afterwards.",
        ],
        "cta_label": "Book a free consultation",
        "cta_href": "/contact/",
    },
    "services": [
        {
            "number": "01",
            "id": "business-systems",
            "title": "Custom Business Systems",
            "description": "When an important business process has become too complicated for spreadsheets, email and generic software, a purpose-built system can bring the workflow, data and business rules into one place.",
            "suitable_for": [
                "project and job management",
                "customer and account workflows",
                "internal operational platforms",
                "role-based internal tools",
                "dashboards and structured operational data",
                "specialised administration systems",
                "business processes that do not fit generic SaaS products",
            ],
            "situation": "Your business already has a working process, but the software supporting it is fragmented, manual or increasingly difficult to manage.",
            "provides": "I work with you to understand the existing process, identify what should be preserved or improved, and build the system around those requirements.",
        },
        {
            "number": "02",
            "id": "automation",
            "title": "Process & Workflow Automation",
            "description": "Repetitive work is often a sign that the process, rather than the employee, needs better tooling.",
            "suitable_for": [
                "automated document generation",
                "report generation",
                "approval workflows",
                "recurring data processing",
                "structured hand-offs between teams",
                "pricing and quotation workflows",
                "integration between existing systems",
                "administrative processes with predictable rules",
            ],
            "situation": "Employees repeatedly copy data, assemble documents, perform the same checks or move information between systems.",
            "provides": "I identify which parts of the workflow can be automated safely and build the automation into a process that remains understandable and maintainable.",
        },
        {
            "number": "03",
            "id": "technical-software",
            "title": "Technical & Engineering Software",
            "description": "Some business processes are difficult to solve with generic software because the workflow depends on technical rules, calculations or specialised domain knowledge.",
            "suitable_for": [
                "engineering calculations",
                "technical product-selection systems",
                "configuration logic",
                "pricing engines",
                "rules-based workflows",
                "technical reports and datasheets",
                "structured engineering data",
                "specialised internal tooling",
            ],
            "situation": "Important technical logic currently lives in spreadsheets, formulas, documents or the knowledge of individual employees.",
            "provides": "I translate those rules into maintainable software while working directly with the people who understand the underlying technical process.",
        },
        {
            "number": "04",
            "id": "existing-systems",
            "title": "Existing System Improvement",
            "description": "Replacing an existing application is not always the right answer. Sometimes the better investment is to improve what already works.",
            "suitable_for": [
                "adding functionality to existing systems",
                "replacing fragile parts of an application",
                "improving performance",
                "production reliability work",
                "modernising workflows",
                "database and data-model improvements",
                "integrations",
                "deployment and infrastructure improvements",
            ],
            "situation": "The existing system provides business value but has become difficult to maintain, extend or operate reliably.",
            "provides": "I assess the current system and focus on changes that improve its usefulness without introducing unnecessary redevelopment.",
        },
    ],
    "focused": {
        "heading": "A focused service, not generic IT outsourcing.",
        "paragraphs": [
            "My work is centred on business software and the processes around it. I do not position myself as a general IT support provider, marketing agency or commodity website builder.",
            "Where a project requires adjacent infrastructure, deployment or integration work, I can handle that as part of delivering the software.",
        ],
    },
    "consultation": {
        "eyebrow": "START HERE",
        "heading": "The first conversation is free.",
        "paragraphs": [
            "The initial consultation is a working session of up to one hour.",
            "We will discuss the process you want to improve, how it currently works, where the friction is and what an appropriate solution might look like.",
            "There is no requirement to proceed with custom development.",
            "If existing software already solves the problem adequately, or if I believe custom software would be a poor investment, I will say so.",
        ],
        "cta_label": "Book a free consultation",
        "cta_href": "/contact/",
    },
}


# ---------------------------------------------------------------------
# Selected Work (Phase 5, spec §23–§26). All copy below is the final
# approved spec copy, verbatim. Case studies are version-controlled data:
# a future case study is a new dict plus one URL line — no CMS, no model.
# ---------------------------------------------------------------------

WORK_PAGE = {
    "eyebrow": "SELECTED WORK",
    "heading": "Examples of systems built around real business processes.",
    "intro": "These case studies focus on the problem, the system and my involvement rather than screenshots or technology demonstrations.",
}

CASE_STUDY_ENGINEERING_DOC = {
    "slug": "engineering-document-workflow-system",
    "category": "ENGINEERING / INTERNAL BUSINESS SYSTEM",
    "title": "Engineering Document & Workflow System",
    "summary": "A bespoke internal platform designed to centralise engineering project information, document workflows, approvals and operational records.",
    "sections": [
        {
            "heading": "Context",
            "paragraphs": [
                "Engineering work often produces a large amount of structured project information, calculations, documentation and review history. When those processes are distributed across spreadsheets, files and manual administration, maintaining consistency becomes increasingly difficult.",
            ],
        },
        {
            "heading": "The Problem",
            "paragraphs": [
                "The internal workflow required a central system capable of bringing project information, engineering processes and generated documentation into a consistent environment.",
                "The solution also needed to support real production use, controlled access and continued development as requirements evolved.",
            ],
        },
        {
            "heading": "The Solution",
            "paragraphs": [
                "I designed and developed a web-based engineering document and workflow system around the organisation's existing operational requirements.",
                "The platform centralises project data and supports structured engineering workflows, generated documents, approval processes, audit history and other operational tooling.",
            ],
        },
        {
            "heading": "My Involvement",
            "paragraphs": [
                "I am responsible for the system across the full lifecycle, including requirements analysis, architecture, backend development, frontend implementation, database design, deployment, infrastructure and ongoing maintenance.",
            ],
        },
        {
            "heading": "Outcome",
            "paragraphs": [
                "The platform provides a central environment for processes that would otherwise depend on a combination of manual administration, disconnected information and document-based workflows.",
                "It remains an actively developed production system, allowing functionality to evolve alongside the organisation's operational requirements.",
            ],
        },
    ],
    "capabilities": [
        "project and engineering data management",
        "document generation",
        "structured approval workflows",
        "audit and change history",
        "user access controls",
        "operational administration",
        "production deployment and backups",
    ],
    "tech_note": "Python / Django / PostgreSQL / HTMX / Docker / Linux",
    "cta": {
        "heading": "Have a similar internal process?",
        "label": "Discuss it with me",
        "href": "/contact/",
    },
}

# Client-anonymous by design (spec §25): no client or company name, no
# identifying URLs, branding, pricing, internal names, dates or metrics.
CASE_STUDY_SALES_ENGINEERING = {
    "slug": "sales-engineering-platform",
    "category": "ENGINEERING / SALES & TECHNICAL PLATFORM",
    "title": "Sales & Engineering Platform",
    "summary": "A production platform combining project management, technical product selection, pricing, automated reporting and controlled external workflows.",
    "sections": [
        {
            "heading": "Context",
            "paragraphs": [
                "The business process combines commercial and technical work. Users need to manage projects, select appropriate products, apply business and engineering rules, generate technical documentation and produce pricing information from the same underlying data.",
            ],
        },
        {
            "heading": "The Problem",
            "paragraphs": [
                "Managing these workflows across separate tools creates duplication and makes it difficult to maintain a consistent source of project, product and pricing information.",
            ],
        },
        {
            "heading": "The Solution",
            "paragraphs": [
                "I built and continue to develop a bespoke web platform that brings the commercial and engineering workflows into one system.",
                "The platform supports internal staff as well as controlled external workflows, with permissions and available functionality changing according to the user's role and access context.",
            ],
        },
        {
            "heading": "My Involvement",
            "paragraphs": [
                "My involvement covers system design, application architecture, backend and frontend development, data modelling, report generation, deployment, infrastructure, maintenance and ongoing feature development.",
            ],
        },
        {
            "heading": "Outcome",
            "paragraphs": [
                "The system provides a single platform for workflows that span sales, technical product selection, pricing and documentation.",
                "It continues to operate as a live production application and is developed further as business requirements change.",
            ],
        },
    ],
    "capabilities": [
        "project management",
        "technical product selection",
        "engineering business rules",
        "pricing logic",
        "automated datasheet generation",
        "pricing and reporting workflows",
        "internal and external access modes",
        "role-based permissions",
        "production infrastructure and backups",
    ],
    "tech_note": "Python / Django / PostgreSQL / HTMX / Docker / Linux / Nginx",
    "cta": {
        "heading": None,
        "label": "Discuss a similar system",
        "href": "/contact/",
    },
}

CASE_STUDIES_BY_SLUG = {
    CASE_STUDY_ENGINEERING_DOC["slug"]: CASE_STUDY_ENGINEERING_DOC,
    CASE_STUDY_SALES_ENGINEERING["slug"]: CASE_STUDY_SALES_ENGINEERING,
}


def work(request):
    """Selected Work index (spec §23)."""
    return render(
        request,
        "core/work.html",
        {"page": WORK_PAGE, "case_studies": CASE_STUDIES},
    )


def case_study(request, slug):
    """Shared case-study page (spec §24–§25). Canonical Phase 3 routes."""
    study = CASE_STUDIES_BY_SLUG.get(slug)
    if study is None:
        raise Http404(f"No case study with slug '{slug}'.")
    return render(request, "core/case_study.html", {"study": study})


def privacy(request):
    """Privacy Policy page (Phase 9, spec §58).

    The displayed effective date is derived from the canonical
    PRIVACY_NOTICE_VERSION so the page can never show a date that disagrees
    with the version recorded on new submissions.
    """
    version = settings.PRIVACY_NOTICE_VERSION
    try:
        parsed = datetime.strptime(version, "%Y-%m-%d")
        effective_date = f"{parsed.day} {parsed:%B %Y}"
    except ValueError:
        effective_date = version
    return render(
        request, "core/privacy.html", {"privacy_effective_date": effective_date}
    )


# ----------------------------------------------------------------------
# Phase 10: error handlers, sitemap and robots (spec §53).
# ----------------------------------------------------------------------

def page_not_found(request, exception):
    """Custom 404 handler. Renders the final approved copy; the template
    carries a noindex meta tag and emits no canonical/OG metadata, so an
    unknown URL can never create misleading indexing behaviour."""
    return render(request, "errors/404.html", status=404)


def server_error(request):
    """Custom 500 handler. No debug or exception detail is ever rendered."""
    return render(request, "errors/500.html", status=500)


def sitemap(request):
    """/sitemap.xml — the intended indexable public pages (spec §53).

    Static URL list from core.seo.SITEMAP_PATHS; canonical apex HTTPS URLs;
    no lastmod dates (no fake change-tracking data). Admin, contact success
    and error pages are excluded by construction.
    """
    urls = "".join(
        f"<url><loc>{escape(seo.canonical_url(path))}</loc></url>"
        for path in seo.SITEMAP_PATHS
    )
    content = (
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        f"{urls}</urlset>"
    )
    return HttpResponse(content, content_type="application/xml")


def robots(request):
    """/robots.txt — valid, references the sitemap, blocks nothing public.
    The admin path is intentionally absent (see core.middleware)."""
    return HttpResponse(seo.ROBOTS_TXT, content_type="text/plain")
