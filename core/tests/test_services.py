"""Phase 4 tests: services page structure, approved copy, anchors and links.

Validates spec §16–§22: the hero, all four service sections in order with
their canonical anchor IDs and full approved copy (description, suitable-for
list, typical situation, what Eugene provides), the focused-service
qualification section, the free consultation section, cross-page homepage
anchor links, and non-regression (no placeholders, imagery, external URLs or
generic service creep).
"""

import re

import pytest
from django.conf import settings
from django.urls import reverse

# Section markers in the exact order the spec requires them to appear.
SECTION_MARKERS = [
    # Hero (§16)
    ">SERVICES</p>",
    "Software designed around the way your business operates.",
    "I help businesses replace inefficient manual processes, unsuitable generic tools and fragmented workflows with software built around their actual requirements.",
    "The starting point is always the business problem. The technology comes afterwards.",
    # Custom Business Systems (§17)
    "When an important business process has become too complicated for spreadsheets, email and generic software, a purpose-built system can bring the workflow, data and business rules into one place.",
    # Process & Workflow Automation (§18)
    "Repetitive work is often a sign that the process, rather than the employee, needs better tooling.",
    # Technical & Engineering Software (§19)
    "Some business processes are difficult to solve with generic software because the workflow depends on technical rules, calculations or specialised domain knowledge.",
    # Existing System Improvement (§20)
    "Replacing an existing application is not always the right answer. Sometimes the better investment is to improve what already works.",
    # Focused service (§21)
    "A focused service, not generic IT outsourcing.",
    # Free consultation (§22)
    "START HERE",
    "The first conversation is free.",
]

SERVICES = [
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
        "title": "Process &amp; Workflow Automation",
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
        "title": "Technical &amp; Engineering Software",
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
]


@pytest.mark.django_db
class TestServicesStructure:
    def _html(self, client):
        return client.get(reverse("core:services")).content.decode()

    def _main(self, client):
        return self._html(client).split("<main")[1].split("</main>")[0]

    def test_services_returns_200(self, client):
        assert client.get(reverse("core:services")).status_code == 200

    def test_page_title_uses_spec_value(self, client):
        assert "<title>Custom Software Development Services | Eugene Holt</title>" in self._html(client)

    def test_exactly_one_h1_with_exact_copy(self, client):
        html = self._html(client)
        assert html.count("<h1") == 1
        assert "Software designed around the way your business operates." in html

    def test_all_sections_present_in_spec_order(self, client):
        main = self._main(client)
        positions = [main.find(marker) for marker in SECTION_MARKERS]
        assert all(position != -1 for position in positions), "A required section marker is missing"
        assert positions == sorted(positions), "Sections appear out of spec order"

    def test_hero_body_paragraphs_and_cta(self, client):
        main = self._main(client)
        assert "I help businesses replace inefficient manual processes, unsuitable generic tools and fragmented workflows with software built around their actual requirements." in main
        assert "The starting point is always the business problem. The technology comes afterwards." in main
        self._assert_cta(main)

    def test_canonical_anchor_ids_exist_exactly_once_with_scroll_margin(self, client):
        html = self._html(client)
        for service in SERVICES:
            opening = (
                f'<section id="{service["id"]}" aria-labelledby="{service["id"]}-heading" '
                'class="section scroll-mt-20 border-t border-line">'
            )
            assert opening in html, f'Missing canonical section opening for #{service["id"]}'
            assert html.count(f'id="{service["id"]}"') == 1

    def test_four_service_h2s_in_order(self, client):
        main = self._main(client)
        positions = [main.find("<h2", main.find(f'id="{service["id"]}-heading"')) for service in SERVICES]
        assert all(position != -1 for position in positions)
        assert positions == sorted(positions), "Service H2s appear out of spec order"
        for service in SERVICES:
            assert service["title"] in main
        # Monospace labels 01–04.
        for service in SERVICES:
            assert f'<p class="font-mono text-h3 font-medium text-accent">{service["number"]}</p>' in main

    def test_each_service_full_approved_copy(self, client):
        main = self._main(client)
        for service in SERVICES:
            assert service["description"] in main
            for item in service["suitable_for"]:
                assert item in main, f"Missing suitable-for item for {service['id']}: {item}"
            assert service["situation"] in main
            assert service["provides"] in main

    def test_suitable_for_lists_are_scannable_two_column_lists(self, client):
        main = self._main(client)
        assert main.count('<ul class="mt-4 grid gap-x-8 sm:grid-cols-2">') == 4
        # Sub-block labels are real headings, present once per service.
        assert main.count(">Suitable for</h3>") == 4
        assert main.count(">Typical situation</h3>") == 4
        assert main.count(">What Eugene provides</h3>") == 4

    def test_business_problem_precedes_technology(self, client):
        main = self._main(client)
        problem = main.find("The starting point is always the business problem. The technology comes afterwards.")
        first_service = main.find("Custom Business Systems")
        assert problem != -1 and first_service != -1
        assert problem < first_service

    def test_focused_service_section(self, client):
        main = self._main(client)
        assert "A focused service, not generic IT outsourcing." in main
        assert "My work is centred on business software and the processes around it. I do not position myself as a general IT support provider, marketing agency or commodity website builder." in main
        assert "Where a project requires adjacent infrastructure, deployment or integration work, I can handle that as part of delivering the software." in main

    def test_consultation_section_copy_and_cta(self, client):
        main = self._main(client)
        assert ">START HERE</p>" in main
        assert "The first conversation is free." in main
        assert "The initial consultation is a working session of up to one hour." in main
        assert "We will discuss the process you want to improve, how it currently works, where the friction is and what an appropriate solution might look like." in main
        assert "There is no requirement to proceed with custom development." in main
        assert "If existing software already solves the problem adequately, or if I believe custom software would be a poor investment, I will say so." in main
        self._assert_cta(main)

    @staticmethod
    def _assert_cta(main):
        """Both page CTAs are primary buttons to /contact/ labelled with the
        approved copy (button partial renders the label after whitespace)."""
        assert main.count('<a href="/contact/" class="btn btn-primary">') == 2
        assert main.count("Book a free consultation") == 2

    def test_consultation_is_the_only_dark_section(self, client):
        html = self._html(client)
        assert 'class="on-dark bg-dark text-on-dark"' in html
        assert html.count("bg-dark") == 2  # consultation section + footer


@pytest.mark.django_db
class TestHomepageToServicesAnchors:
    def test_homepage_service_links_target_canonical_anchors(self, client):
        main = client.get(reverse("core:home")).content.decode().split("<main")[1].split("</main>")[0]
        for anchor in ["business-systems", "automation", "technical-software", "existing-systems"]:
            assert f'<a href="/services/#{anchor}" class="link-text mt-auto">Learn more' in main

    def test_every_homepage_anchor_resolves_on_services_page(self, client):
        services_html = client.get(reverse("core:services")).content.decode()
        for anchor in ["business-systems", "automation", "technical-software", "existing-systems"]:
            assert f'id="{anchor}"' in services_html


@pytest.mark.django_db
class TestServicesNonRegression:
    def _html(self, client):
        return client.get(reverse("core:services")).content.decode()

    def test_no_placeholder_content_remains(self, client):
        for forbidden in ["Placeholder", "placeholder", "PLACEHOLDER", "Phase 1", "Phase 4."]:
            assert forbidden not in self._html(client)

    def test_no_imagery_or_iconography_in_main_content(self, client):
        main = self._html(client).split("<main")[1].split("</main>")[0]
        assert "<img" not in main
        assert "<svg" not in main

    def test_no_external_urls(self, client):
        # Phase 10: absolute canonical/OG/JSON-LD URLs are first-party only.
        html = self._html(client).replace(settings.SITE_ORIGIN, "").replace("https://schema.org", "")
        assert "http://" not in html
        assert "https://" not in html

    def test_aria_labelledby_targets_exist_and_are_unique(self, client):
        html = self._html(client)
        for section_id in [
            "services-hero-heading",
            "business-systems-heading",
            "automation-heading",
            "technical-software-heading",
            "existing-systems-heading",
            "focused-heading",
            "consultation-heading",
        ]:
            assert f'id="{section_id}"' in html
            assert html.count(f'id="{section_id}"') == 1

    def test_no_generic_service_headings_introduced(self, client):
        """The qualifying copy (§21) may mention adjacent work in body text,
        but no generic service may appear as a heading."""
        headings = re.findall(r"<h[1-3][^>]*>(.*?)</h[1-3]>", self._html(client), flags=re.DOTALL)
        forbidden = [
            "web development",
            "website design",
            "api development",
            "hosting",
            "it support",
            "cloud consulting",
            "software outsourcing",  # exact approved §21 H2 uses "IT outsourcing"
        ]
        for phrase in forbidden:
            assert not any(phrase in heading.lower() for heading in headings), f"Forbidden generic heading: {phrase}"
