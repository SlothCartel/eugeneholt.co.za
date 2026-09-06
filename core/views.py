"""Views for the core app.

Homepage context (Phase 3) holds the final approved spec copy (§9–§15) as
structured data so templates loop over reusable components. Case-study
routes are canonical placeholders pending Phase 5 content.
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
    return render(request, "core/services.html")


def work(request):
    return render(request, "core/work.html")


def privacy(request):
    return render(request, "core/privacy.html")


def case_study_placeholder(title):
    """Return a view rendering the shared canonical case-study placeholder."""

    def placeholder(request):
        return render(request, "core/case_study_placeholder.html", {"title": title})

    return placeholder
