"""Contact enquiry form (Phase 6, spec §28).

Field names, labels, required/optional rules, helper text and maximum lengths
are fixed by the spec and mirrored by the ContactSubmission model. All
validation is server-side Django validation; the native `required` attribute
is plain HTML (no custom JavaScript, and the form works without JavaScript).
The privacy checkbox records acknowledgement of the privacy notice — it is
not marketing consent and triggers no subscription.
"""

from django import forms

# First part of the acknowledgement sentence (spec §28). The template appends
# the linked "Privacy Policy" text pointing at /privacy/.
PRIVACY_ACKNOWLEDGEMENT_LABEL = (
    "I understand that the information I submit will be stored and used to respond to my "
    "enquiry in accordance with the"
)

_FIELD_CLASS = {"class": "field"}


class ContactForm(forms.Form):
    """Public contact form (spec §28). Metadata fields are deliberately absent."""

    name = forms.CharField(
        max_length=120,
        label="Your name",
        widget=forms.TextInput(attrs=_FIELD_CLASS),
    )
    company = forms.CharField(
        max_length=160,
        label="Company",
        widget=forms.TextInput(attrs=_FIELD_CLASS),
    )
    email = forms.EmailField(
        max_length=254,
        label="Email address",
        widget=forms.EmailInput(attrs=_FIELD_CLASS),
    )
    company_description = forms.CharField(
        max_length=1000,
        required=False,
        label="What does your company do?",
        help_text="A sentence or two is enough.",
        widget=forms.Textarea(attrs=_FIELD_CLASS),
    )
    problem = forms.CharField(
        max_length=5000,
        label="What process or problem would you like to improve?",
        help_text=(
            "Describe how it works today and what is causing difficulty. "
            "Technical detail is not required."
        ),
        widget=forms.Textarea(attrs=_FIELD_CLASS),
    )
    current_tools = forms.CharField(
        max_length=1500,
        required=False,
        label="What do you currently use?",
        help_text="For example: spreadsheets, email, existing software or a manual process.",
        widget=forms.Textarea(attrs=_FIELD_CLASS),
    )
    privacy_acknowledged = forms.BooleanField(label=PRIVACY_ACKNOWLEDGEMENT_LABEL)
