"""Phase 9 privacy-page and privacy-versioning tests (spec §58, §72).

Covers: route availability, all eleven spec §58 sections, the effective-date
display derived from the canonical privacy notice version, truthful Phase-8-
deferred notification wording, absence of tracking/analytics claims, footer
and form privacy links, and version immutability for historical submissions.
"""

import pytest
from django.conf import settings
from django.test import Client, override_settings
from django.urls import reverse

from contact.models import ContactSubmission
from contact.tests.test_views import post_contact, valid_post_data

pytestmark = pytest.mark.django_db

PRIVACY_URL = "/privacy/"


def get_privacy_html():
    return Client().get(PRIVACY_URL).content.decode()


# --------------------------------------------------------------------- #
# Route and content                                                      #
# --------------------------------------------------------------------- #
class TestPrivacyPage:
    def test_privacy_returns_200(self):
        assert Client().get(PRIVACY_URL).status_code == 200

    def test_all_eleven_sections_present(self):
        html = get_privacy_html()
        for heading in (
            "1. Who is responsible for your information?",
            "2. Information I collect",
            "3. Why I collect it",
            "4. How the information is stored",
            "5. Notifications",
            "6. How long information is kept",
            "7. Sharing of information",
            "8. Cookies",
            "9. Your rights",
            "10. Complaints",
            "11. Changes",
        ):
            assert heading in html

    def test_key_content_present(self):
        html = get_privacy_html()
        assert "Protection of Personal Information Act 4 of 2013" in html
        assert "I do not sell personal information." in html
        assert "Information Regulator of South Africa" in html
        # Retention wording matches the actual purge behaviour (12 months).
        assert "deleted within 12 months" in html

    def test_effective_date_displayed(self):
        # Derived from PRIVACY_NOTICE_VERSION = 2026-09-01.
        assert "Last updated: 1 September 2026" in get_privacy_html()

    def test_h1(self):
        html = get_privacy_html()
        assert "<h1" in html and ">Privacy Policy</h1>" in html

    def test_no_cookie_banner(self):
        html = get_privacy_html()
        assert "cookie banner" not in html.lower()
        assert "consent to cookies" not in html.lower()
        # The necessary-cookie disclosure remains (spec §56).
        assert "cross-site request forgery" in html


class TestPrivacyTruthfulness:
    """Privacy copy must reflect actual current processing (spec §58)."""

    def test_does_not_claim_notifications_are_active(self):
        # Phase 8 is deferred: no ntfy notification is sent today.
        html = get_privacy_html()
        assert "No automated notification is currently sent" in html

    def test_does_not_imply_ntfy_is_active(self):
        html = get_privacy_html()
        for fragment in (
            "notification may be sent",
            "ntfy",
            "notification service is sent",
            "is sent through a notification service",
        ):
            assert fragment not in html

    def test_discloses_actual_abuse_prevention_data(self):
        html = get_privacy_html()
        assert "one-way hashed record of your IP address" in html
        assert "your raw IP address is never stored" in html
        assert "user-agent" in html
        assert "about an hour" in html  # rate-limit record retention

    def test_no_analytics_or_tracking_claims(self):
        html = get_privacy_html()
        for fragment in (
            "Google Analytics",
            "Meta Pixel",
            "Hotjar",
            "Clarity",
            "advertising cookies",
            "analytics cookies",
        ):
            assert fragment not in html

    def test_no_processors_not_in_use(self):
        # No notification-infrastructure processor is claimed while Phase 8
        # is deferred.
        html = get_privacy_html()
        assert "notification infrastructure" not in html

    def test_page_has_no_third_party_scripts(self):
        html = get_privacy_html()
        assert 'src="/static/src/app.js"' in html
        # Phase 10: absolute canonical/OG/JSON-LD URLs are first-party only;
        # no external script/font/tracker hosts are referenced.
        html = html.replace(settings.SITE_ORIGIN, "").replace("https://schema.org", "")
        for fragment in ("http://", "https://"):
            assert fragment not in html


class TestPrivacyLinks:
    def test_footer_privacy_link_on_home(self):
        html = Client().get("/").content.decode()
        assert 'href="/privacy/"' in html

    def test_form_privacy_link_on_contact(self):
        html = Client().get(reverse("contact:contact")).content.decode()
        assert '<a href="/privacy/" class="link-text">Privacy Policy</a>' in html

    def test_privacy_page_linked_from_both_form_and_footer(self):
        contact_html = Client().get(reverse("contact:contact")).content.decode()
        assert "/privacy/" in contact_html


# --------------------------------------------------------------------- #
# Versioning                                                             #
# --------------------------------------------------------------------- #
class TestPrivacyVersioning:
    def test_valid_submission_stores_current_version(self, settings):
        post_contact()
        assert (
            ContactSubmission.objects.get().privacy_notice_version
            == settings.PRIVACY_NOTICE_VERSION
        )

    def test_displayed_date_matches_version(self, settings):
        assert settings.PRIVACY_NOTICE_VERSION == "2026-09-01"
        assert "1 September 2026" in get_privacy_html()

    def test_historical_row_keeps_its_version_when_settings_change(self, settings):
        post_contact()
        original = ContactSubmission.objects.get()
        assert original.privacy_notice_version == "2026-09-01"

        with override_settings(PRIVACY_NOTICE_VERSION="2027-01-01"):
            post_contact(valid_post_data())
            newer = (
                ContactSubmission.objects.exclude(pk=original.pk).get()
            )
            assert newer.privacy_notice_version == "2027-01-01"

        original.refresh_from_db()
        # Existing submissions retain the version originally recorded.
        assert original.privacy_notice_version == "2026-09-01"
