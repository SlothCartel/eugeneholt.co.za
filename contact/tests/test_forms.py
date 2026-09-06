"""Phase 6 form tests: field definitions, validation rules and the mandatory
privacy acknowledgement (spec §28)."""

import pytest

from contact.forms import PRIVACY_ACKNOWLEDGEMENT_LABEL, ContactForm


def valid_data():
    return {
        "name": "John Smith",
        "company": "Acme Engineering",
        "email": "john@acme.co.za",
        "company_description": "We manufacture industrial pumps.",
        "problem": "Quotations are assembled by hand in spreadsheets.",
        "current_tools": "Spreadsheets and email.",
        "privacy_acknowledged": "on",
    }


class TestFieldDefinitions:
    def test_field_names_and_order(self):
        assert list(ContactForm.base_fields) == [
            "name",
            "company",
            "email",
            "company_description",
            "problem",
            "current_tools",
            "privacy_acknowledged",
        ]

    def test_exact_labels(self):
        form = ContactForm()
        assert form.fields["name"].label == "Your name"
        assert form.fields["company"].label == "Company"
        assert form.fields["email"].label == "Email address"
        assert form.fields["company_description"].label == "What does your company do?"
        assert (
            form.fields["problem"].label
            == "What process or problem would you like to improve?"
        )
        assert form.fields["current_tools"].label == "What do you currently use?"

    def test_exact_help_text(self):
        form = ContactForm()
        assert form.fields["company_description"].help_text == "A sentence or two is enough."
        assert form.fields["problem"].help_text == (
            "Describe how it works today and what is causing difficulty. "
            "Technical detail is not required."
        )
        assert form.fields["current_tools"].help_text == (
            "For example: spreadsheets, email, existing software or a manual process."
        )

    def test_required_and_optional_fields(self):
        form = ContactForm()
        assert form.fields["name"].required
        assert form.fields["company"].required
        assert form.fields["email"].required
        assert form.fields["problem"].required
        assert form.fields["privacy_acknowledged"].required
        assert not form.fields["company_description"].required
        assert not form.fields["current_tools"].required

    def test_maximum_lengths(self):
        form = ContactForm()
        assert form.fields["name"].max_length == 120
        assert form.fields["company"].max_length == 160
        assert form.fields["email"].max_length == 254
        assert form.fields["company_description"].max_length == 1000
        assert form.fields["problem"].max_length == 5000
        assert form.fields["current_tools"].max_length == 1500

    def test_design_system_widget_classes(self):
        form = ContactForm()
        for name in ("name", "company", "email", "company_description", "problem", "current_tools"):
            assert form.fields[name].widget.attrs.get("class") == "field"

    def test_textarea_widgets_for_long_fields(self):
        form = ContactForm()
        from django import forms as dj_forms

        for name in ("company_description", "problem", "current_tools"):
            assert isinstance(form.fields[name].widget, dj_forms.Textarea)

    def test_privacy_acknowledgement_label_text(self):
        form = ContactForm()
        assert PRIVACY_ACKNOWLEDGEMENT_LABEL == (
            "I understand that the information I submit will be stored and used to respond to "
            "my enquiry in accordance with the"
        )
        assert form.fields["privacy_acknowledged"].label == PRIVACY_ACKNOWLEDGEMENT_LABEL


class TestValidation:
    def test_valid_data_is_valid(self):
        assert ContactForm(data=valid_data()).is_valid()

    def test_optional_fields_omitted(self):
        data = valid_data()
        data.pop("company_description")
        data.pop("current_tools")
        form = ContactForm(data=data)
        assert form.is_valid()
        assert form.cleaned_data["company_description"] == ""
        assert form.cleaned_data["current_tools"] == ""

    def test_optional_fields_empty(self):
        data = valid_data()
        data["company_description"] = ""
        data["current_tools"] = ""
        assert ContactForm(data=data).is_valid()

    @pytest.mark.parametrize("missing", ["name", "company", "email", "problem"])
    def test_missing_required_field(self, missing):
        data = valid_data()
        data.pop(missing)
        form = ContactForm(data=data)
        assert not form.is_valid()
        assert missing in form.errors

    def test_privacy_acknowledgement_missing(self):
        data = valid_data()
        data.pop("privacy_acknowledged")
        form = ContactForm(data=data)
        assert not form.is_valid()
        assert "privacy_acknowledged" in form.errors

    def test_invalid_email(self):
        data = valid_data()
        data["email"] = "not-an-email"
        form = ContactForm(data=data)
        assert not form.is_valid()
        assert "email" in form.errors

    def test_whitespace_only_required_values_rejected(self):
        data = valid_data()
        data["name"] = "   "
        data["problem"] = "\t \n"
        form = ContactForm(data=data)
        assert not form.is_valid()
        assert "name" in form.errors
        assert "problem" in form.errors

    def test_whitespace_stripped_from_values(self):
        data = valid_data()
        data["name"] = "  John Smith  "
        form = ContactForm(data=data)
        assert form.is_valid()
        assert form.cleaned_data["name"] == "John Smith"

    @pytest.mark.parametrize(
        ("field", "maximum"),
        [
            ("name", 120),
            ("company", 160),
            ("company_description", 1000),
            ("problem", 5000),
            ("current_tools", 1500),
        ],
    )
    def test_maximum_length_exceeded(self, field, maximum):
        data = valid_data()
        data[field] = "a" * (maximum + 1)
        form = ContactForm(data=data)
        assert not form.is_valid()
        assert field in form.errors

    @pytest.mark.parametrize(
        ("field", "maximum"),
        [
            ("name", 120),
            ("company", 160),
            ("company_description", 1000),
            ("problem", 5000),
            ("current_tools", 1500),
        ],
    )
    def test_maximum_length_boundary_is_valid(self, field, maximum):
        data = valid_data()
        data[field] = "a" * maximum
        form = ContactForm(data=data)
        assert form.is_valid(), form.errors

    def test_email_maximum_length_exceeded(self):
        data = valid_data()
        data["email"] = "a" * 243 + "@example.com"  # 255 chars
        form = ContactForm(data=data)
        assert not form.is_valid()
        assert "email" in form.errors

    def test_valid_values_survive_other_field_failure(self):
        data = valid_data()
        data["company"] = ""  # only company is invalid
        form = ContactForm(data=data)
        assert not form.is_valid()
        # Values from other fields remain available and unchanged.
        assert form.errors == {"company": ["This field is required."]}
        assert form.data["name"] == "John Smith"
        assert form.data["email"] == "john@acme.co.za"
