"""Phase 3 tests: homepage structure, approved copy, links and non-regression.

Validates spec §9–§15: every required section in order, exact approved copy,
CTA/link destinations, the dark consultation section, and the absence of any
Phase 2 placeholder/demo content.
"""

import pytest
from django.conf import settings
from django.urls import reverse

# Section markers in the exact order the spec requires them to appear.
SECTION_MARKERS = [
    # Hero
    "CUSTOM BUSINESS SOFTWARE",
    "Custom software for businesses that have outgrown spreadsheets, manual processes and generic tools.",
    # Services overview
    "WHAT I DO",
    "Software for complicated business processes.",
    # Free consultation (dark)
    "FREE INITIAL CONSULTATION",
    "Not sure whether custom software is the right solution?",
    # How I Work
    "HOW I WORK",
    "From operational problem to working software.",
    # Selected Work preview
    "SELECTED WORK",
    "Software built around real operational requirements.",
    # About
    "ABOUT",
    "Software engineering with end-to-end ownership.",
    # Final CTA
    "Have a process that could work better?",
]


@pytest.mark.django_db
class TestHomepageStructure:
    def _html(self, client):
        return client.get(reverse("core:home")).content.decode()

    def _main(self, client):
        return self._html(client).split("<main")[1].split("</main>")[0]

    def test_home_returns_200(self, client):
        assert client.get(reverse("core:home")).status_code == 200

    def test_page_title_uses_spec_value(self, client):
        assert "<title>Custom Business Software &amp; Automation | Eugene Holt</title>" in self._html(client)

    def test_exactly_one_h1_with_exact_copy(self, client):
        html = self._html(client)
        assert html.count("<h1") == 1
        assert "Custom software for businesses that have outgrown spreadsheets, manual processes and generic tools." in html

    def test_all_sections_present_in_spec_order(self, client):
        html = self._html(client)
        positions = [html.find(marker) for marker in SECTION_MARKERS]
        assert all(position != -1 for position in positions), "A required section marker is missing"
        assert positions == sorted(positions), "Sections appear out of spec order"

    def test_hero_supporting_copy_and_reassurance(self, client):
        main = self._main(client)
        assert "I design and build business systems, technical software and workflow automation around the way your company actually works." in main
        assert "No obligation. If an existing solution already fits the problem, I will recommend that instead." in main

    def test_hero_cta_destinations(self, client):
        main = self._main(client)
        assert '<a href="/contact/" class="btn btn-primary">' in main
        assert '<a href="/services/" class="btn btn-secondary">' in main
        assert "Book a free consultation" in main
        assert "Explore services" in main

    def test_service_cards_with_phase4_anchor_links(self, client):
        main = self._main(client)
        expected = [
            ("01 / BUSINESS SYSTEMS", "Custom Business Systems", "/services/#business-systems"),
            ("02 / AUTOMATION", "Process Automation", "/services/#automation"),
            ("03 / TECHNICAL SOFTWARE", "Technical Software", "/services/#technical-software"),
            ("04 / EXISTING SYSTEMS", "Existing System Improvement", "/services/#existing-systems"),
        ]
        for identifier, title, href in expected:
            assert identifier in main
            assert title in main
            assert f'<a href="{href}" class="link-text mt-auto">Learn more' in main

    def test_consultation_cta_leads_to_contact(self, client):
        main = self._main(client)
        assert '<a href="/contact/" class="btn btn-primary">' in main
        assert "Discuss your process" in main
        assert "No obligation to proceed with a development project." in main

    def test_consultation_body_paragraphs(self, client):
        main = self._main(client)
        assert "You do not need to arrive with a technical specification." in main
        assert "I offer a free initial consultation of up to one hour to understand how the current process works, where the problems are and whether custom software would genuinely benefit your business." in main
        assert "If an existing product or a simpler approach already solves the problem well, I will tell you." in main

    def test_consultation_is_dark_and_only_dark_section(self, client):
        """Spec §11: the consultation section is the only major dark
        full-width section (the footer is the other dark surface)."""
        html = self._html(client)
        assert 'class="on-dark bg-dark text-on-dark"' in html
        assert html.count("bg-dark") == 2  # consultation section + footer

    def test_five_process_stages_with_exact_copy(self, client):
        main = self._main(client)
        stages = [
            ("01", "Understand", "We start with the current process, the people involved, the pain points and what a successful outcome would look like."),
            ("02", "Evaluate", "I assess whether custom development is justified and whether an existing product or simpler solution would make more sense."),
            ("03", "Design", "If custom software is appropriate, I translate the requirements into a clear technical approach, scope and implementation plan."),
            ("04", "Build", "The system is developed iteratively, with working functionality reviewed throughout the process rather than only at the end."),
            ("05", "Deploy &amp; Support", "I handle production deployment and can continue maintaining, supporting and improving the system after launch."),
        ]
        for number, title, description in stages:
            assert number in main
            assert title in main
            assert description in main
        # The stage sequence is an ordered list.
        assert "<ol" in main

    def test_selected_work_cards_use_canonical_urls(self, client):
        main = self._main(client)
        assert "ENGINEERING / INTERNAL SYSTEM" in main
        assert "Engineering Document &amp; Workflow System" in main
        assert "A centralised internal platform for managing engineering projects, document workflows, approvals, generated outputs and operational records." in main
        assert "Project workflows" in main
        assert '<a href="/work/engineering-document-workflow-system/"' in main
        assert "ENGINEERING / SALES PLATFORM" in main
        assert "Sales &amp; Engineering Platform" in main
        assert "A bespoke platform combining project management, technical product selection, pricing logic, automated documentation and controlled customer-facing workflows." in main
        assert '<a href="/work/sales-engineering-platform/"' in main
        assert "View case study" in main

    def test_selected_work_section_cta(self, client):
        assert '<a href="/work/" class="link-text mt-10 inline-block">View all selected work' in self._main(client)

    def test_about_biography_copy(self, client):
        main = self._main(client)
        assert "I&#x27;m Eugene Holt, a software engineer based in South Africa." in main
        assert "I work on custom business systems from the initial requirements and architecture through development, deployment and ongoing production support." in main
        assert "My background is strongest in engineering and technical business software, where the challenge is often less about building another application and more about understanding complicated processes well enough to improve them." in main
        assert "I hold a BSc in Information Technology and work professionally on production systems used by engineering businesses and their clients." in main

    def test_final_cta_copy_and_destination(self, client):
        main = self._main(client)
        assert "Have a process that could work better?" in main
        assert "Tell me how it works today. We can figure out whether software is the right next step." in main
        assert '<a href="/contact/" class="btn btn-primary">' in main
        assert "Book a free consultation" in main

    def test_no_imagery_or_iconography_in_main_content(self, client):
        main = self._main(client)
        assert "<img" not in main
        assert "<svg" not in main


@pytest.mark.django_db
class TestHomepageNonRegression:
    def _html(self, client):
        return client.get(reverse("core:home")).content.decode()

    def test_no_placeholder_or_demo_content_remains(self, client):
        html = self._html(client)
        for forbidden in [
            "Placeholder",
            "placeholder",
            "DESIGN SYSTEM",
            "Reusable CTA section",
            "Component /",
            "COMPONENT",
        ]:
            assert forbidden not in html

    def test_no_external_urls_in_homepage_html(self, client):
        # Phase 10: absolute canonical/OG/JSON-LD URLs are first-party only.
        html = self._html(client).replace(settings.SITE_ORIGIN, "").replace("https://schema.org", "")
        assert "http://" not in html
        assert "https://" not in html

    def test_aria_labelledby_targets_exist(self, client):
        """Every aria-labelledby reference points at a real id (no duplicates)."""
        html = self._html(client)
        for section_id in [
            "hero-heading",
            "services-heading",
            "consultation-heading",
            "process-heading",
            "work-heading",
            "about-heading",
            "final-cta-heading",
        ]:
            assert f'id="{section_id}"' in html
            assert html.count(f'id="{section_id}"') == 1


@pytest.mark.django_db
class TestCaseStudyRoutes:
    def test_canonical_case_study_routes_resolve(self, client):
        for url, title in [
            ("/work/engineering-document-workflow-system/", "Engineering Document &amp; Workflow System"),
            ("/work/sales-engineering-platform/", "Sales &amp; Engineering Platform"),
        ]:
            response = client.get(url)
            assert response.status_code == 200
            html = response.content.decode()
            assert title in html
            assert html.count("<h1") == 1

    def test_case_study_routes_use_canonical_names(self, client):
        assert reverse("core:case-study-engineering-document") == "/work/engineering-document-workflow-system/"
        assert reverse("core:case-study-sales-engineering") == "/work/sales-engineering-platform/"
