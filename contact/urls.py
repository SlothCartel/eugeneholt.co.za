from django.urls import path

from . import views

app_name = "contact"

urlpatterns = [
    path("", views.contact, name="contact"),
    # Success page (spec §30). Route name is referenced by the PRG redirect.
    path("thanks/", views.thanks, name="thanks"),
]
