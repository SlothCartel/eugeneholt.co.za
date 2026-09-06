"""Phase 1 smoke tests: public routes render and the compiled stylesheet is wired up."""

import pytest
from django.urls import reverse


@pytest.mark.django_db
class TestPublicRoutes:
    def test_home_returns_200(self, client):
        response = client.get(reverse("core:home"))
        assert response.status_code == 200

    def test_services_returns_200(self, client):
        response = client.get(reverse("core:services"))
        assert response.status_code == 200

    def test_work_returns_200(self, client):
        response = client.get(reverse("core:work"))
        assert response.status_code == 200

    def test_privacy_returns_200(self, client):
        response = client.get(reverse("core:privacy"))
        assert response.status_code == 200

    def test_contact_returns_200(self, client):
        response = client.get(reverse("contact:contact"))
        assert response.status_code == 200


@pytest.mark.django_db
class TestCompiledStylesheet:
    def test_base_template_references_compiled_stylesheet(self, client):
        response = client.get(reverse("core:home"))
        assert 'href="/static/dist/app.css"' in response.content.decode()

    def test_compiled_stylesheet_exists(self):
        from pathlib import Path

        from django.conf import settings

        compiled = Path(settings.BASE_DIR) / "static" / "dist" / "app.css"
        assert compiled.exists(), "Run `npm run build:css` to compile the stylesheet."
        assert compiled.stat().st_size > 1000
