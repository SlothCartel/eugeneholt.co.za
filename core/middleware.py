"""Phase 10 noindex middleware (spec §53).

Sets an `X-Robots-Tag: noindex, nofollow` response header on the Django
admin and the contact success page. This is a crawler hint only — it does
not replace authentication (admin) or the GET-only design of the success
page, and it must never be treated as an access control.

The admin path is deliberately NOT listed in robots.txt: robots.txt is not
a security control and disallowing would only advertise the route.
"""

from django.conf import settings

_THANKS_PATH = "/contact/thanks/"


class NoindexMiddleware:
    """Mark admin and contact-success responses as noindex via header."""

    def __init__(self, get_response):
        self.get_response = get_response
        admin = "/" + settings.ADMIN_URL.strip("/")
        self._admin_prefix = admin if admin.endswith("/") else f"{admin}/"

    def __call__(self, request):
        response = self.get_response(request)
        if request.path.startswith(self._admin_prefix) or request.path == _THANKS_PATH:
            response["X-Robots-Tag"] = "noindex, nofollow"
        return response
