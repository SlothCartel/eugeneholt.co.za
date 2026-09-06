"""Phase 2 tests: reusable component partials render correctly.

Covers the button, eyebrow, section-heading, service-card, case-study-card,
CTA section, form-field and error-state components (spec §10, §13, §15, §47,
§48, §50).
"""

from django import forms
from django.template.loader import render_to_string


class DemoForm(forms.Form):
    """Minimal form mirroring the widget-attr convention documented in
    form-field.html (forms apply the .field class themselves)."""

    name = forms.CharField(
        label="Your name",
        help_text="A sentence or two is enough.",
        max_length=120,
        widget=forms.TextInput(attrs={"class": "field"}),
    )


class TestButtonComponent:
    def test_primary_anchor(self):
        html = render_to_string(
            "partials/components/button.html",
            {"href": "/contact/", "label": "Book a free consultation"},
        )
        assert '<a href="/contact/" class="btn btn-primary">' in html
        assert "Book a free consultation" in html

    def test_secondary_anchor(self):
        html = render_to_string(
            "partials/components/button.html",
            {"href": "/services/", "label": "Explore services", "variant": "secondary"},
        )
        assert 'class="btn btn-secondary"' in html

    def test_native_button_defaults_to_submit(self):
        html = render_to_string(
            "partials/components/button.html",
            {"label": "Request a free consultation"},
        )
        assert '<button type="submit" class="btn btn-primary"' in html

    def test_native_button_custom_type(self):
        html = render_to_string(
            "partials/components/button.html",
            {"label": "Send", "type": "button"},
        )
        assert '<button type="button"' in html

    def test_disabled_anchor_sets_aria_disabled(self):
        html = render_to_string(
            "partials/components/button.html",
            {"href": "/contact/", "label": "Unavailable", "disabled": True},
        )
        assert 'aria-disabled="true"' in html

    def test_disabled_button_uses_native_attribute(self):
        html = render_to_string(
            "partials/components/button.html",
            {"label": "Unavailable", "disabled": True},
        )
        assert " disabled" in html

    def test_optional_arrow(self):
        html = render_to_string(
            "partials/components/button.html",
            {"href": "/work/", "label": "View all selected work", "arrow": True},
        )
        assert "&rarr;" in html


class TestEyebrowComponent:
    def test_eyebrow_renders_label_and_classes(self):
        html = render_to_string(
            "partials/components/eyebrow.html", {"label": "WHAT I DO"}
        )
        assert '<p class="eyebrow">WHAT I DO</p>' in html


class TestSectionHeadingComponent:
    def test_eyebrow_heading_and_intro(self):
        html = render_to_string(
            "partials/components/section-heading.html",
            {
                "eyebrow": "WHAT I DO",
                "heading": "Software for complicated business processes.",
                "intro": "I focus on systems where existing tools no longer fit.",
                "class": "mb-12",
            },
        )
        assert '<p class="eyebrow">WHAT I DO</p>' in html
        assert '<h2 class="mt-3 text-h2 font-medium">Software for complicated business processes.</h2>' in html
        assert "I focus on systems where existing tools no longer fit." in html
        assert '<div class="mb-12">' in html

    def test_intro_is_optional(self):
        html = render_to_string(
            "partials/components/section-heading.html", {"heading": "Heading only"}
        )
        assert "text-muted" not in html


class TestServiceCardComponent:
    def test_card_renders_number_label_and_link(self):
        html = render_to_string(
            "partials/components/service-card.html",
            {
                "number": "01",
                "number_label": "BUSINESS SYSTEMS",
                "title": "Custom Business Systems",
                "description": "Purpose-built internal software.",
                "link_href": "/services/#business-systems",
                "link_label": "Learn more",
            },
        )
        assert "01 / BUSINESS SYSTEMS" in html
        assert "<h3" in html
        assert "Custom Business Systems" in html
        assert "Purpose-built internal software." in html
        assert '<a href="/services/#business-systems"' in html
        assert "Learn more" in html

    def test_card_without_link(self):
        html = render_to_string(
            "partials/components/service-card.html",
            {
                "number": "02",
                "number_label": "AUTOMATION",
                "title": "Process Automation",
                "description": "Replace repetitive administration.",
            },
        )
        assert '<a href' not in html

    def test_card_uses_foundation_styling(self):
        html = render_to_string(
            "partials/components/service-card.html",
            {"number": "01", "number_label": "X", "title": "T", "description": "D"},
        )
        assert 'class="card ' in html
        assert "font-mono" in html


class TestCaseStudyCardComponent:
    def test_card_renders_metadata_tags_and_cta(self):
        html = render_to_string(
            "partials/components/case-study-card.html",
            {
                "category": "ENGINEERING / INTERNAL SYSTEM",
                "title": "Engineering Document & Workflow System",
                "summary": "A centralised internal platform.",
                "capabilities": ["Project workflows", "Document generation"],
                "cta_href": "/work/engineering-document-workflow-system/",
            },
        )
        assert "ENGINEERING / INTERNAL SYSTEM" in html
        assert "Engineering Document &amp; Workflow System" in html
        assert "Project workflows" in html
        assert "Document generation" in html
        assert '<a href="/work/engineering-document-workflow-system/"' in html
        assert "View case study" in html

    def test_capabilities_list_is_labelled(self):
        html = render_to_string(
            "partials/components/case-study-card.html",
            {
                "category": "CAT",
                "title": "T",
                "summary": "S",
                "capabilities": ["Reporting"],
                "cta_href": "/work/",
            },
        )
        assert 'aria-label="Capabilities"' in html


class TestCtaSectionComponent:
    def test_cta_section_renders_dark_treatment(self):
        html = render_to_string(
            "partials/cta.html",
            {
                "eyebrow": "FREE INITIAL CONSULTATION",
                "heading": "Not sure whether custom software is the right solution?",
                "copy": "You do not need to arrive with a technical specification.",
                "button_label": "Discuss your process",
                "button_href": "/contact/",
                "support": "No obligation to proceed with a development project.",
            },
        )
        assert 'aria-labelledby="cta-heading"' in html
        assert "bg-dark" in html
        assert "on-dark" in html
        assert 'id="cta-heading"' in html
        assert '<a href="/contact/" class="btn btn-primary"' in html
        assert "No obligation to proceed" in html


class TestFormFieldComponent:
    def _render_field(self, form):
        return render_to_string(
            "partials/components/form-field.html", {"field": form["name"]}
        )

    def test_label_above_field(self):
        html = self._render_field(DemoForm())
        assert '<label for="id_name"' in html
        # Label appears before the input in source order.
        assert html.index("<label") < html.index("<input")

    def test_helper_text_below_field(self):
        html = self._render_field(DemoForm())
        assert 'id="id_name_helptext"' in html
        assert "A sentence or two is enough." in html

    def test_error_state_is_wired_to_the_field(self):
        form = DemoForm(data={})
        assert not form.is_valid()
        html = self._render_field(form)
        # Django 5.2 renders aria-invalid and aria-describedby automatically;
        # the partial hand-renders the matching ids (spec §50).
        assert 'aria-invalid="true"' in html
        assert 'aria-describedby="id_name_helptext id_name_error"' in html
        assert 'id="id_name_error"' in html
        assert "This field is required." in html

    def test_no_error_markup_without_errors(self):
        html = self._render_field(DemoForm())
        assert "id_name_error" not in html
        assert "aria-invalid" not in html

    def test_widget_receives_field_class(self):
        html = self._render_field(DemoForm())
        assert 'class="field"' in html


class TestFormErrorComponent:
    def test_error_message_rendered_below_field_id(self):
        form = DemoForm(data={})
        assert not form.is_valid()
        html = render_to_string(
            "partials/components/form-error.html", {"field": form["name"]}
        )
        assert 'id="id_name_error"' in html
        assert "text-error" in html
        assert "This field is required." in html
