"""Phase 2 tests: global shell, navigation, footer and self-hosted fonts.

These validate the reusable shell every page extends (spec §7–§8, §42, §50).
"""

from pathlib import Path

import pytest
from django.conf import settings
from django.urls import reverse
from django.utils import timezone


@pytest.mark.django_db
class TestShellStructure:
    def _home_html(self, client):
        return client.get(reverse("core:home")).content.decode()

    def test_skip_link_is_first_focusable_element(self, client):
        html = self._home_html(client)
        assert '<a href="#main-content" class="skip-link">Skip to content</a>' in html
        body = html.split("<body", 1)[1]
        first_anchor = body.find("<a ")
        assert body[first_anchor:].startswith('<a href="#main-content"')

    def test_semantic_landmarks_present(self, client):
        html = self._home_html(client)
        assert '<header id="site-header">' in html
        assert '<nav aria-label="Primary"' in html
        assert '<nav id="mobile-menu" aria-label="Mobile"' in html
        assert '<main id="main-content" tabindex="-1"' in html
        assert "<footer" in html

    def test_skip_link_target_matches_main(self, client):
        html = self._home_html(client)
        assert 'href="#main-content"' in html
        assert 'id="main-content"' in html

    def test_wordmark_links_home(self, client):
        html = self._home_html(client)
        assert '<a href="/" class="font-sans text-body-lg font-semibold' in html
        assert "Eugene Holt" in html

    def test_desktop_navigation_contains_expected_items(self, client):
        html = self._home_html(client)
        nav = html.split('<nav aria-label="Primary"')[1].split("</nav>")[0]
        for label, href in [
            ("Services", "/services/"),
            ("Selected Work", "/work/"),
            ("Contact", "/contact/"),
        ]:
            assert f'<a href="{href}" class="nav-link">{label}</a>' in nav
        # Persistent CTA (spec §7): Free Consultation in the header.
        assert '<a href="/contact/" class="btn btn-primary">Free Consultation</a>' in nav

    def test_mobile_menu_button_and_panel_are_wired(self, client):
        html = self._home_html(client)
        assert '<button id="menu-toggle"' in html
        assert 'aria-expanded="true"' in html
        assert 'aria-controls="mobile-menu"' in html
        assert '<nav id="mobile-menu"' in html
        # Mobile panel includes the Home item, which desktop nav omits (spec §7).
        mobile_nav = html.split('<nav id="mobile-menu"')[1].split("</nav>")[0]
        assert '<a href="/" class="nav-link block py-3"' in mobile_nav
        for href in ["/services/", "/work/", "/contact/"]:
            assert f'href="{href}"' in mobile_nav
        assert "Free Consultation" in mobile_nav

    def test_mobile_menu_button_has_accessible_label(self, client):
        html = self._home_html(client)
        assert 'aria-label="Menu"' in html

    def test_menu_icons_are_decorative(self, client):
        html = self._home_html(client)
        toggle = html.split("<button")[1].split("</button>")[0]
        assert toggle.count('aria-hidden="true"') == 2


@pytest.mark.django_db
class TestActiveNavigation:
    def test_services_link_marked_current_on_services_page(self, client):
        html = client.get(reverse("core:services")).content.decode()
        assert '<a href="/services/" class="nav-link" aria-current="page">Services</a>' in html

    def test_work_link_marked_current_on_work_page(self, client):
        html = client.get(reverse("core:work")).content.decode()
        assert '<a href="/work/" class="nav-link" aria-current="page">Selected Work</a>' in html

    def test_contact_link_marked_current_on_contact_page(self, client):
        html = client.get(reverse("contact:contact")).content.decode()
        assert '<a href="/contact/" class="nav-link" aria-current="page">Contact</a>' in html

    def test_no_current_page_on_home_desktop_nav(self, client):
        html = client.get(reverse("core:home")).content.decode()
        nav = html.split('<nav aria-label="Primary"')[1].split("</nav>")[0]
        assert "aria-current" not in nav


@pytest.mark.django_db
class TestFooter:
    def _footer(self, client):
        html = client.get(reverse("core:home")).content.decode()
        return html.split("<footer")[1].split("</footer>")[0]

    def test_footer_identity_and_subtext(self, client):
        footer = self._footer(client)
        assert "Eugene Holt" in footer
        assert "Software Engineer" in footer
        assert "Business Systems &amp; Automation" in footer

    def test_footer_links(self, client):
        footer = self._footer(client)
        for label, href in [
            ("Services", "/services/"),
            ("Selected Work", "/work/"),
            ("Contact", "/contact/"),
            ("Privacy", "/privacy/"),
        ]:
            assert f'<a href="{href}" class="nav-link">{label}</a>' in footer

    def test_footer_copyright_line(self, client):
        footer = self._footer(client)
        year = timezone.now().year
        assert f"&copy; {year} Eugene Holt" in footer
        assert "South Africa" in footer

    def test_footer_uses_dark_surface(self, client):
        footer = self._footer(client)
        assert "bg-dark" in footer
        assert "on-dark" in footer


@pytest.mark.django_db
class TestSelfHostedFonts:
    """Spec §42: both fonts served locally; no runtime font-CDN requests."""

    def _home_html(self, client):
        return client.get(reverse("core:home")).content.decode()

    def test_no_external_font_or_script_requests_in_html(self, client):
        # Phase 10: absolute canonical/OG/JSON-LD URLs are first-party only.
        html = (
            self._home_html(client)
            .replace(settings.SITE_ORIGIN, "")
            .replace("https://schema.org", "")
        )
        for forbidden in [
            "fonts.googleapis",
            "fonts.gstatic",
            "googleapis.com",
            "gstatic.com",
            "cdn.jsdelivr",
            "unpkg.com",
            "http://",
            "https://",
        ]:
            assert forbidden not in html, f"Unexpected external reference: {forbidden}"

    def test_local_script_is_served_from_static(self, client):
        html = self._home_html(client)
        assert '<script defer src="/static/src/app.js"></script>' in html

    def test_font_asset_files_exist(self):
        fonts_dir = Path(settings.BASE_DIR) / "static" / "fonts"
        expected = [
            "ibm-plex-sans-latin-400-normal.woff2",
            "ibm-plex-sans-latin-500-normal.woff2",
            "ibm-plex-sans-latin-600-normal.woff2",
            "jetbrains-mono-latin-400-normal.woff2",
            "jetbrains-mono-latin-500-normal.woff2",
        ]
        for name in expected:
            path = fonts_dir / name
            assert path.exists(), f"Missing self-hosted font: {name}"
            assert path.stat().st_size > 1000

    def test_font_licences_are_vendored(self):
        fonts_dir = Path(settings.BASE_DIR) / "static" / "fonts"
        assert (fonts_dir / "LICENSE-ibm-plex.txt").exists()
        assert (fonts_dir / "LICENSE-jetbrains-mono.txt").exists()

    def test_compiled_css_declares_local_fonts_only(self):
        compiled = (
            Path(settings.BASE_DIR) / "static" / "dist" / "app.css"
        ).read_text()
        assert compiled.count("@font-face") == 5
        assert compiled.count("url(../fonts/") == 5
        # Every @font-face src is a local relative path — no remote font URLs
        # and no external CSS imports at runtime.
        assert "url(http" not in compiled
        assert "@import" not in compiled

    def test_brand_colours_are_defined_centrally(self):
        """All spec §43 colours live in the @theme token block of the source
        stylesheet; the shell never scatters one-off colour values."""
        source = (Path(settings.BASE_DIR) / "static" / "src" / "app.css").read_text()
        start = source.index("@theme {")
        end = source.index("/* ----", start)
        theme_block = source[start:end]
        assert "--color-background" in theme_block  # sanity: block extracted
        for token in [
            "#f6f5f1",
            "#ffffff",
            "#171816",
            "#62645f",
            "#d8d8d2",
            "#1b211e",
            "#315c4c",
            "#26493c",
            "#e5ece8",
            "#a63a36",
            "#356747",
        ]:
            assert token in theme_block, f"Colour {token} not defined in @theme"
        # Tokens drive the compiled build (spot check).
        compiled = (
            Path(settings.BASE_DIR) / "static" / "dist" / "app.css"
        ).read_text()
        for token in ["--color-accent:#315c4c", "--color-dark:#1b211e", "--color-error:#a63a36"]:
            assert token in compiled, f"Token missing from build: {token}"
