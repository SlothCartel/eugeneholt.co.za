"""Phase 10 tests: SEO metadata, structured data, sitemap, robots, noindex,
identity/social assets and error pages (spec §51–§54, §69).

Every metadata value asserted here traces back to core.seo / approved page
copy; nothing invents identity facts, handles, addresses, reviews or ratings.
"""

import json
import re
import struct
from pathlib import Path

import pytest
from django.conf import settings
from django.test import RequestFactory
from django.urls import resolve, reverse

from core import seo
from core.views import server_error

BASE = settings.SITE_ORIGIN

# (URL name, expected <title>) for every intended indexable public page.
# Titles follow spec §51 verbatim where defined there.
INDEXABLE = [
    ("core:home", "Custom Business Software & Automation | Eugene Holt"),
    ("core:services", "Custom Software Development Services | Eugene Holt"),
    ("core:work", "Selected Software Engineering Work | Eugene Holt"),
    ("core:privacy", "Privacy Policy | Eugene Holt"),
    ("contact:contact", "Free Software Consultation | Eugene Holt"),
]

CASE_STUDY_NAMES = [
    "core:case-study-engineering-document",
    "core:case-study-sales-engineering",
]


def _expected_path(name):
    return reverse(name)


def _all_indexable():
    return [(name, title) for name, title in INDEXABLE] + [
        (name, None) for name in CASE_STUDY_NAMES
    ]


def _get(client, name):
    return client.get(_expected_path(name))


def _extract_json_ld(html: str) -> dict:
    match = re.search(
        r'<script type="application/ld\+json">(.*?)</script>', html, re.DOTALL
    )
    assert match, "JSON-LD script tag missing"
    return json.loads(match.group(1))


def _png_dimensions(data: bytes) -> tuple[int, int]:
    assert data[:8] == b"\x89PNG\r\n\x1a\n"
    width, height = struct.unpack(">II", data[16:24])
    return width, height


@pytest.mark.django_db
class TestPageMetadata:
    def test_unique_titles(self, client):
        titles = []
        for name, _expected in _all_indexable():
            html = _get(client, name).content.decode()
            match = re.search(r"<title>(.*?)</title>", html, re.DOTALL)
            assert match, name
            titles.append(match.group(1))
        assert len(titles) == len(set(titles)), "titles must be unique"

    def test_spec_titles_render_verbatim(self, client):
        for name, title in INDEXABLE:
            html = _get(client, name).content.decode()
            expected = f"<title>{title.replace('&', '&amp;')}</title>"
            assert expected in html, name

    def test_unique_descriptions(self, client):
        descriptions = []
        for name, _title in _all_indexable():
            html = _get(client, name).content.decode()
            match = re.search(
                r'<meta name="description" content="([^"]+)">', html
            )
            assert match, f"missing description on {name}"
            assert len(match.group(1)) > 40, f"description too thin on {name}"
            descriptions.append(match.group(1))
        assert len(descriptions) == len(set(descriptions))

    def test_case_study_titles_and_descriptions_derived_from_content(self, client):
        from core.views import CASE_STUDIES_BY_SLUG  # noqa: PLC0415

        for name in CASE_STUDY_NAMES:
            path = _expected_path(name)
            html = client.get(path).content.decode()
            study = CASE_STUDIES_BY_SLUG[resolve(path).kwargs["slug"]]
            assert f"<title>{study['title']} | Eugene Holt</title>".replace("&", "&amp;") in html
            assert f'content="{study["summary"]}"' in html

    def test_canonical_apex_url_per_page(self, client):
        for name, _title in _all_indexable():
            path = _expected_path(name)
            html = client.get(path).content.decode()
            assert f'<link rel="canonical" href="{BASE}{path}">' in html, name

    def test_canonical_is_apex_not_www(self, client):
        html = _get(client, "core:home").content.decode()
        assert "www.eugeneholt.co.za" not in html
        assert BASE.startswith("https://eugeneholt.co.za")

    def test_open_graph_metadata(self, client):
        for name, _title in _all_indexable():
            path = _expected_path(name)
            html = client.get(path).content.decode()
            title = re.search(r"<title>(.*?)</title>", html, re.DOTALL).group(1)
            assert f'<meta property="og:title" content="{title}">' in html, name
            assert f'<meta property="og:url" content="{BASE}{path}">' in html, name
            assert '<meta property="og:type" content="website">' in html, name
            assert (
                f'<meta property="og:image" content="{BASE}/static/images/og-image.png">'
                in html
            ), name
            assert '<meta property="og:image:width" content="1200">' in html
            assert '<meta property="og:image:height" content="630">' in html

    def test_twitter_card_metadata(self, client):
        html = _get(client, "core:home").content.decode()
        assert '<meta name="twitter:card" content="summary_large_image">' in html
        assert '<meta name="twitter:title" content="Custom Business Software &amp; Automation | Eugene Holt">' in html
        assert f'<meta name="twitter:image" content="{BASE}/static/images/og-image.png">' in html
        # No account handle exists — none may be invented (spec §53).
        assert "twitter:site" not in html
        assert "twitter:creator" not in html

    def test_no_placeholder_metadata(self, client):
        for name, _title in _all_indexable():
            html = _get(client, name).content.decode()
            for bad in ("TODO", "Lorem ipsum", "placeholder", "example.com", "xxx"):
                assert bad not in html, f"{bad!r} on {name}"

    def test_non_indexable_pages_have_no_seo_tags(self, client):
        html = client.get("/contact/thanks/").content.decode()
        assert '<meta name="description"' not in html
        assert 'rel="canonical"' not in html
        assert "og:title" not in html
        assert "twitter:card" not in html


@pytest.mark.django_db
class TestNoindex:
    def test_contact_thanks_noindex_meta_and_header(self, client):
        response = client.get("/contact/thanks/")
        assert response.status_code == 200
        html = response.content.decode()
        assert '<meta name="robots" content="noindex">' in html
        assert response["X-Robots-Tag"] == "noindex, nofollow"

    def test_admin_noindex_header(self, client):
        response = client.get("/admin/login/")
        assert response.status_code == 200  # anonymous users see the login page
        assert response["X-Robots-Tag"] == "noindex, nofollow"

    def test_public_pages_not_noindexed(self, client):
        for name, _title in _all_indexable():
            response = _get(client, name)
            assert response.status_code == 200, name
            html = response.content.decode()
            assert 'name="robots"' not in html, name
            assert "noindex" not in html, name
            assert "noindex" not in response.headers.get("X-Robots-Tag", ""), name


@pytest.mark.django_db
class TestStructuredData:
    def _graph(self, client):
        html = _get(client, "core:home").content.decode()
        return _extract_json_ld(html)["@graph"]

    def test_json_parses_with_expected_types(self, client):
        data = _extract_json_ld(_get(client, "core:home").content.decode())
        assert data["@context"] == "https://schema.org"
        types = sorted(node["@type"] for node in data["@graph"])
        assert types == ["Person", "ProfessionalService"]

    def test_supported_fields_only(self, client):
        person, service = self._graph(client)
        assert person["name"] == "Eugene Holt"
        assert person["jobTitle"] == "Software Engineer"
        assert person["url"] == f"{BASE}/"
        assert person["address"] == {"@type": "PostalAddress", "addressCountry": "ZA"}
        assert service["name"] == "Eugene Holt"
        assert service["url"] == f"{BASE}/"
        assert service["areaServed"] == {"@type": "Country", "name": "South Africa"}
        names = [
            offer["itemOffered"]["name"]
            for offer in service["hasOfferCatalog"]["itemListElement"]
        ]
        assert len(names) == 4

    def test_no_fabricated_fields(self, client):
        data = _extract_json_ld(_get(client, "core:home").content.decode())
        blob = json.dumps(data).lower()
        for forbidden in (
            "telephon", "streetaddress", "addresslocality", "aggregaterating",
            "reviewrating", "review", "samewith", "price", "openinghours",
            '"@type":"review', "linkedin", "twitter.com", "github",
        ):
            assert forbidden not in blob, forbidden

    def test_no_client_names_or_case_study_content(self, client):
        data = _extract_json_ld(_get(client, "core:home").content.decode())
        blob = json.dumps(data).lower()
        # Case-study subjects are deliberately anonymous; the structured
        # data must not leak them either.
        for client_name in ("workflow system", "sales engineering platform"):
            assert client_name not in blob

    def test_json_ld_on_every_public_page(self, client):
        for name, _title in _all_indexable():
            html = _get(client, name).content.decode()
            _extract_json_ld(html)  # must parse on each page


@pytest.mark.django_db
class TestSitemap:
    def test_sitemap_returns_valid_xml(self, client):
        response = client.get("/sitemap.xml")
        assert response.status_code == 200
        assert response["Content-Type"] == "application/xml"
        body = response.content.decode()
        assert body.startswith('<?xml version="1.0" encoding="UTF-8"?>')
        assert '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' in body

    def test_intended_public_urls_included(self, client):
        body = client.get("/sitemap.xml").content.decode()
        for path in seo.SITEMAP_PATHS:
            assert f"<loc>{BASE}{path}</loc>" in body
        assert len(re.findall(r"<url>", body)) == 7

    def test_excluded_routes_absent(self, client):
        body = client.get("/sitemap.xml").content.decode()
        assert "/contact/thanks/" not in body
        assert "/admin" not in body

    def test_no_lastmod_dates(self, client):
        body = client.get("/sitemap.xml").content.decode()
        assert "lastmod" not in body

    def test_apex_urls_only(self, client):
        body = client.get("/sitemap.xml").content.decode()
        assert "<loc>https://www." not in body
        assert "<loc>http://" not in body


@pytest.mark.django_db
class TestRobots:
    def test_robots_valid(self, client):
        response = client.get("/robots.txt")
        assert response.status_code == 200
        assert response["Content-Type"] == "text/plain"
        body = response.content.decode()
        assert "User-agent: *" in body
        assert f"Sitemap: {BASE}/sitemap.xml" in body
        # Nothing public may be disallowed.
        assert "Disallow" not in body
        # The admin route is deliberately not advertised.
        assert "admin" not in body


@pytest.mark.django_db
class TestAssets:
    def test_favicon_links_in_base(self, client):
        html = _get(client, "core:home").content.decode()
        assert 'rel="icon"' in html
        assert "/static/images/favicon.svg" in html
        assert "/static/images/favicon-32.png" in html
        assert 'rel="apple-touch-icon"' in html
        assert "/static/images/apple-touch-icon.png" in html

    @pytest.mark.parametrize(
        "asset", ["images/favicon.svg", "images/favicon-32.png",
                  "images/apple-touch-icon.png", "images/og-image.png"]
    )
    def test_static_assets_exist(self, asset):
        from django.contrib.staticfiles import finders  # noqa: PLC0415

        assert finders.find(asset), f"missing static asset: {asset}"

    def test_og_image_dimensions_exact(self):
        data = (Path(settings.STATICFILES_DIRS[0]) / "images" / "og-image.png").read_bytes()
        assert _png_dimensions(data) == (1200, 630)

    def test_favicon_png_dimensions(self):
        images = Path(settings.STATICFILES_DIRS[0]) / "images"
        assert _png_dimensions((images / "favicon-32.png").read_bytes()) == (32, 32)
        assert _png_dimensions((images / "apple-touch-icon.png").read_bytes()) == (180, 180)

    def test_no_external_asset_urls(self, client):
        for name, _title in _all_indexable():
            html = _get(client, name).content.decode()
            for match in re.findall(r'(?:src|href)="(https?://[^"]+)"', html):
                assert match.startswith(BASE), f"unexpected external URL: {match}"


@pytest.mark.django_db
class TestErrorPages:
    def test_unknown_url_returns_real_404_with_final_copy(self, client):
        response = client.get("/definitely-not-a-real-page/")
        assert response.status_code == 404
        html = response.content.decode()
        assert "That page doesn't exist." in html
        assert "The page may have moved, or the address may be incorrect." in html
        assert "Return home" in html
        assert "View services" in html
        assert '<meta name="robots" content="noindex">' in html
        assert 'rel="canonical"' not in html
        assert "Traceback" not in html

    def test_500_handler_renders_final_copy_without_debug_detail(self):
        request = RequestFactory().get("/")
        response = server_error(request)
        assert response.status_code == 500
        html = response.content.decode()
        assert "Something went wrong." in html
        assert "The request could not be completed. Please try again shortly." in html
        assert "Return home" in html
        assert '<meta name="robots" content="noindex">' in html
        for forbidden in ("Traceback", "Exception", "DEBUG", "stack"):
            assert forbidden not in html

    def test_error_handlers_registered(self):
        from config import urls as root_urls  # noqa: PLC0415

        assert root_urls.handler404.__name__ == "page_not_found"
        assert root_urls.handler500.__name__ == "server_error"

    def test_error_pages_use_site_shell(self, client):
        html = client.get("/definitely-not-a-real-page/").content.decode()
        assert '<main id="main-content"' in html
        assert "<footer" in html
        assert '<nav aria-label="Primary"' in html


@pytest.mark.django_db
class TestSemantics:
    def test_single_h1_per_public_page(self, client):
        for name, _title in _all_indexable():
            html = _get(client, name).content.decode()
            assert html.count("<h1") == 1, name
        assert client.get("/contact/thanks/").content.decode().count("<h1") == 1

    def test_no_duplicate_ids(self, client):
        pages = [name for name, _ in _all_indexable()] + ["contact:thanks"]
        for name in pages:
            html = _get(client, name).content.decode()
            ids = re.findall(r'\bid="([^"]+)"', html)
            assert len(ids) == len(set(ids)), f"duplicate ids on {name}: {ids}"

    def test_landmarks_present_on_error_pages_too(self, client):
        html = client.get("/definitely-not-a-real-page/").content.decode()
        for landmark in ("<header", "<nav", "<main", "<footer"):
            assert landmark in html

    def test_all_internal_links_resolve(self, client):
        for name, _title in _all_indexable():
            html = _get(client, name).content.decode()
            for href in re.findall(r'href="(/[^"#]*)"', html):
                if href.startswith("//") or href.startswith("/static/"):
                    continue
                try:
                    resolve(href)
                except Exception as exc:  # noqa: BLE001
                    pytest.fail(f"dead internal link {href!r} on {name}: {exc}")


@pytest.mark.django_db
class TestRegressionGuards:
    def test_no_analytics_or_tracking(self, client):
        html = _get(client, "core:home").content.decode()
        for bad in ("google-analytics", "googletagmanager", "gtag", "plausible", "fathom"):
            assert bad not in html.lower()

    def test_no_notification_side_effects_or_claims(self, client):
        # Phase 8 is deferred: no ntfy/notification behaviour or claims may
        # appear on any public page. (The privacy page's one approved
        # reference to a possible future notification service is the
        # Phase 9 truthful wording and is exempt.)
        for name, _title in _all_indexable():
            html = _get(client, name).content.decode()
            assert "ntfy" not in html.lower(), name
            if name != "core:privacy":
                assert "notification" not in html.lower(), name

    def test_thanks_page_untitled_seo(self, client):
        # The success page keeps its own title and gains noindex only.
        html = client.get("/contact/thanks/").content.decode()
        assert "<title>Enquiry received | Eugene Holt</title>" in html
