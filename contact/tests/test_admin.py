"""Phase 1 tests: contact route placeholder and admin availability/auth."""

import pytest
from django.contrib.auth import get_user_model
from django.urls import reverse

User = get_user_model()


@pytest.mark.django_db
class TestAdmin:
    def test_admin_redirects_anonymous_users_to_login(self, client):
        response = client.get(reverse("admin:index"))
        assert response.status_code == 302
        assert "/admin/login/" in response.url

    def test_admin_login_page_returns_200(self, client):
        response = client.get(reverse("admin:login"))
        assert response.status_code == 200
        assert "Log in | Eugene Holt admin" in response.content.decode()

    def test_admin_requires_authentication(self, client):
        """Anonymous requests are redirected to the admin login page."""
        response = client.get(reverse("admin:index"), follow=True)
        assert response.status_code == 200
        assert "admin/login" in response.request["PATH_INFO"]

    def test_development_superuser_can_authenticate(self, client):
        User.objects.create_superuser(
            username="admin", email="admin@example.com", password="test-password-123"
        )
        login = client.login(username="admin", password="test-password-123")
        assert login is True
        response = client.get(reverse("admin:index"))
        assert response.status_code == 200
        assert response.context["user"].is_superuser
