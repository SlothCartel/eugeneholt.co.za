"""Phase 5 tests: Selected Work index and both case studies.

Validates spec §23–§26: index structure and approved intro copy, exactly
the two launch case studies, the full case-study structure for both pages
(category, title, summary, context, problem, solution, key capabilities,
involvement, outcome, technical note, CTA), client anonymity, link
integration (homepage → case studies, index → case studies, case study →
/contact/) and the absence of placeholder content, imagery and external
assets.
"""

import pytest
from django.conf import settings
from django.urls import reverse

ENGINEERING_DOC_URL = "/work/engineering-document-workflow-system/"
SALES_ENGINEERING_URL = "/work/sales-engineering-platform/"

# Client-confidentiality guard (spec §25): the client is never identified.
FORBIDDEN_CLIENT_TOKENS = ["FanMovement", "Fan Movement"]

# Placeholder copy that must be fully removed/replaced.
FORBIDDEN_PLACEHOLDER_COPY = [
    "Phase 1 placeholder",
    "Phase 5",
    "implemented in Phase",
    "Full case study content",
    "PLACEHOLDER",
]

# Approved copy, verbatim (spec §24).
ENGINEERING_DOC = {
    "url": ENGINEERING_DOC_URL,
    "category": "ENGINEERING / INTERNAL BUSINESS SYSTEM",
    "h1": "Engineering Document &amp; Workflow System",
    "summary": "A bespoke internal platform designed to centralise engineering project information, document workflows, approvals and operational records.",
    "sections": [
        ("Context", [
            "Engineering work often produces a large amount of structured project information, calculations, documentation and review history. When those processes are distributed across spreadsheets, files and manual administration, maintaining consistency becomes increasingly difficult.",
        ]),
        ("The Problem", [
            "The internal workflow required a central system capable of bringing project information, engineering processes and generated documentation into a consistent environment.",
            "The solution also needed to support real production use, controlled access and continued development as requirements evolved.",
        ]),
        ("The Solution", [
            "I designed and developed a web-based engineering document and workflow system around the organisation&#x27;s existing operational requirements.",
            "The platform centralises project data and supports structured engineering workflows, generated documents, approval processes, audit history and other operational tooling.",
        ]),
        ("My Involvement", [
            "I am responsible for the system across the full lifecycle, including requirements analysis, architecture, backend development, frontend implementation, database design, deployment, infrastructure and ongoing maintenance.",
        ]),
        ("Outcome", [
            "The platform provides a central environment for processes that would otherwise depend on a combination of manual administration, disconnected information and document-based workflows.",
            "It remains an actively developed production system, allowing functionality to evolve alongside the organisation&#x27;s operational requirements.",
        ]),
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
    "card_category": "ENGINEERING / INTERNAL SYSTEM",
    "card_summary": "A centralised internal platform for managing engineering projects, document workflows, approvals, generated outputs and operational records.",
    "cta_heading": "Have a similar internal process?",
    "cta_label": "Discuss it with me",
}

# Approved copy, verbatim (spec §25) — client-anonymous throughout.
SALES_ENGINEERING = {
    "url": SALES_ENGINEERING_URL,
    "category": "ENGINEERING / SALES &amp; TECHNICAL PLATFORM",
    "h1": "Sales &amp; Engineering Platform",
    "summary": "A production platform combining project management, technical product selection, pricing, automated reporting and controlled external workflows.",
    "sections": [
        ("Context", [
            "The business process combines commercial and technical work. Users need to manage projects, select appropriate products, apply business and engineering rules, generate technical documentation and produce pricing information from the same underlying data.",
        ]),
        ("The Problem", [
            "Managing these workflows across separate tools creates duplication and makes it difficult to maintain a consistent source of project, product and pricing information.",
        ]),
        ("The Solution", [
            "I built and continue to develop a bespoke web platform that brings the commercial and engineering workflows into one system.",
            "The platform supports internal staff as well as controlled external workflows, with permissions and available functionality changing according to the user&#x27;s role and access context.",
        ]),
        ("My Involvement", [
            "My involvement covers system design, application architecture, backend and frontend development, data modelling, report generation, deployment, infrastructure, maintenance and ongoing feature development.",
        ]),
        ("Outcome", [
            "The system provides a single platform for workflows that span sales, technical product selection, pricing and documentation.",
            "It continues to operate as a live production application and is developed further as business requirements change.",
        ]),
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
    "card_category": "ENGINEERING / SALES PLATFORM",
    "card_summary": "A bespoke platform combining project management, technical product selection, pricing logic, automated documentation and controlled customer-facing workflows.",
    "cta_heading": None,
    "cta_label": "Discuss a similar system",
}

CASE_STUDIES = [ENGINEERING_DOC, SALES_ENGINEERING]


@pytest.mark.django_db
class TestSelectedWorkIndex:
    def _html(self, client):
        return client.get(reverse("core:work")).content.decode()

    def _main(self, client):
        return self._html(client).split("<main")[1].split("</main>")[0]

    def test_work_index_returns_200(self, client):
        assert client.get(reverse("core:work")).status_code == 200

    def test_page_title_uses_spec_value(self, client):
        assert "<title>Selected Software Engineering Work | Eugene Holt</title>" in self._html(client)

    def test_exactly_one_h1_with_exact_copy(self, client):
        html = self._html(client)
        assert html.count("<h1") == 1
        assert "Examples of systems built around real business processes." in html

    def test_hero_eyebrow_and_intro(self, client):
        html = self._html(client)
        assert "SELECTED WORK" in html
        assert "These case studies focus on the problem, the system and my involvement rather than screenshots or technology demonstrations." in html

    def test_exactly_two_launch_case_studies_with_approved_content(self, client):
        html = self._html(client)
        assert html.count('<article class="card') == 2
        for study in CASE_STUDIES:
            assert f'<a href="{study["url"]}" class="link-text mt-auto">View case study' in html

    def test_card_content_matches_approved_copy(self, client):
        """Index cards carry the §13 approved card copy; the case-study
        pages carry the §24/§25 page copy."""
        html = self._html(client)
        for study in CASE_STUDIES:
            assert study["card_category"] in html
            assert study["h1"] in html
            assert study["card_summary"] in html

    def test_no_placeholder_copy_remains(self, client):
        html = self._html(client)
        for forbidden in FORBIDDEN_PLACEHOLDER_COPY:
            assert forbidden not in html

    def test_no_imagery_or_external_assets(self, client):
        main = self._main(client)
        assert "<img" not in main
        assert "<svg" not in main
        # Phase 10: absolute canonical/OG/JSON-LD URLs are first-party only.
        html = self._html(client).replace(settings.SITE_ORIGIN, "").replace("https://schema.org", "")
        assert "http://" not in html
        assert "https://" not in html


@pytest.mark.django_db
class TestCaseStudyPages:
    @pytest.mark.parametrize("study", CASE_STUDIES, ids=["engineering-doc", "sales-engineering"])
    def test_returns_200(self, client, study):
        assert client.get(study["url"]).status_code == 200

    @pytest.mark.parametrize("study", CASE_STUDIES, ids=["engineering-doc", "sales-engineering"])
    def test_exactly_one_h1_with_exact_copy(self, client, study):
        html = client.get(study["url"]).content.decode()
        assert html.count("<h1") == 1
        assert f">{study['h1']}</h1>" in html

    @pytest.mark.parametrize("study", CASE_STUDIES, ids=["engineering-doc", "sales-engineering"])
    def test_category_and_summary(self, client, study):
        html = client.get(study["url"]).content.decode()
        assert study["category"] in html
        assert study["summary"] in html

    @pytest.mark.parametrize("study", CASE_STUDIES, ids=["engineering-doc", "sales-engineering"])
    def test_sections_present_in_spec_order(self, client, study):
        """Context → The Problem → The Solution → My Involvement → Outcome."""
        html = client.get(study["url"]).content.decode()
        headings = [heading for heading, _ in study["sections"]]
        positions = [html.find(f">{heading}</h2>") for heading in headings]
        assert all(position != -1 for position in positions), "A required section heading is missing"
        assert positions == sorted(positions), "Sections appear out of spec order"

    @pytest.mark.parametrize("study", CASE_STUDIES, ids=["engineering-doc", "sales-engineering"])
    def test_section_paragraphs_verbatim(self, client, study):
        html = client.get(study["url"]).content.decode()
        for _heading, paragraphs in study["sections"]:
            for paragraph in paragraphs:
                assert paragraph in html

    @pytest.mark.parametrize("study", CASE_STUDIES, ids=["engineering-doc", "sales-engineering"])
    def test_all_approved_capabilities_present(self, client, study):
        html = client.get(study["url"]).content.decode()
        assert "Key capabilities" in html
        for capability in study["capabilities"]:
            assert capability in html

    @pytest.mark.parametrize("study", CASE_STUDIES, ids=["engineering-doc", "sales-engineering"])
    def test_involvement_communicates_ownership(self, client, study):
        """The approved involvement copy is present, in the first person."""
        html = client.get(study["url"]).content.decode()
        involvement = dict(study["sections"])["My Involvement"][0]
        assert involvement in html

    @pytest.mark.parametrize("study", CASE_STUDIES, ids=["engineering-doc", "sales-engineering"])
    def test_technical_note_present_but_subordinate(self, client, study):
        """The technical note is a small monospace paragraph, never a
        primary heading."""
        html = client.get(study["url"]).content.decode()
        assert "Technical note" in html
        assert f'<p class="mt-3 font-mono text-small text-muted">{study["tech_note"]}</p>' in html
        # Not used as an H1/H2 heading.
        h1_block = html.split("<h1", 1)[1].split("</h1>", 1)[0]
        h2_blocks = "".join(part.split("</h2>", 1)[0] for part in html.split("<h2")[1:])
        assert study["tech_note"] not in h1_block
        assert study["tech_note"] not in h2_blocks

    @pytest.mark.parametrize("study", CASE_STUDIES, ids=["engineering-doc", "sales-engineering"])
    def test_cta_leads_to_contact(self, client, study):
        html = client.get(study["url"]).content.decode()
        assert '<a href="/contact/" class="btn btn-primary">' in html
        assert study["cta_label"] in html
        if study["cta_heading"]:
            assert study["cta_heading"] in html

    @pytest.mark.parametrize("study", CASE_STUDIES, ids=["engineering-doc", "sales-engineering"])
    def test_no_placeholder_copy_remains(self, client, study):
        html = client.get(study["url"]).content.decode()
        for forbidden in FORBIDDEN_PLACEHOLDER_COPY:
            assert forbidden not in html

    @pytest.mark.parametrize("study", CASE_STUDIES, ids=["engineering-doc", "sales-engineering"])
    def test_client_anonymity(self, client, study):
        """No client-identifying name appears anywhere in rendered output
        (spec §25)."""
        html = client.get(study["url"]).content.decode()
        for token in FORBIDDEN_CLIENT_TOKENS:
            assert token not in html

    @pytest.mark.parametrize("study", CASE_STUDIES, ids=["engineering-doc", "sales-engineering"])
    def test_no_imagery_or_external_assets(self, client, study):
        response = client.get(study["url"])
        html = response.content.decode()
        main = html.split("<main")[1].split("</main>")[0]
        assert "<img" not in main
        assert "<svg" not in main
        # Phase 10: absolute canonical/OG/JSON-LD URLs are first-party only.
        html = html.replace(settings.SITE_ORIGIN, "").replace("https://schema.org", "")
        assert "http://" not in html
        assert "https://" not in html

    @pytest.mark.parametrize("study", CASE_STUDIES, ids=["engineering-doc", "sales-engineering"])
    def test_aria_labelledby_target_exists(self, client, study):
        html = client.get(study["url"]).content.decode()
        assert 'id="case-study-heading"' in html
        assert html.count('id="case-study-heading"') == 1


@pytest.mark.django_db
class TestWorkLinkIntegration:
    def test_case_study_route_names_are_canonical(self):
        assert reverse("core:case-study-engineering-document") == ENGINEERING_DOC_URL
        assert reverse("core:case-study-sales-engineering") == SALES_ENGINEERING_URL

    def test_homepage_case_study_links_resolve(self, client):
        """The homepage Selected Work preview links must resolve to the
        canonical case-study pages."""
        home_html = client.get(reverse("core:home")).content.decode()
        for study in CASE_STUDIES:
            assert f'<a href="{study["url"]}"' in home_html
            response = client.get(study["url"])
            assert response.status_code == 200
            assert study["h1"] in response.content.decode()

    def test_work_index_cards_resolve(self, client):
        """The /work/ cards must link to both canonical case studies."""
        work_html = client.get(reverse("core:work")).content.decode()
        for study in CASE_STUDIES:
            assert f'<a href="{study["url"]}" class="link-text mt-auto">View case study' in work_html
            assert client.get(study["url"]).status_code == 200

    def test_work_index_in_navigation(self, client):
        """Selected Work stays marked current in the site navigation."""
        html = client.get(reverse("core:work")).content.decode()
        assert '<a href="/work/" class="nav-link" aria-current="page">Selected Work</a>' in html
