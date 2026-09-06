"""Views for the core app.

Homepage context (Phase 3) and services-page context (Phase 4) hold the
final approved spec copy as structured data so templates loop over
reusable components. Case-study routes are canonical placeholders pending
Phase 5 content.
"""

from django.shortcuts import render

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


def work(request):
    return render(request, "core/work.html")


def privacy(request):
    return render(request, "core/privacy.html")


def case_study_placeholder(title):
    """Return a view rendering the shared canonical case-study placeholder."""

    def placeholder(request):
        return render(request, "core/case_study_placeholder.html", {"title": title})

    return placeholder
