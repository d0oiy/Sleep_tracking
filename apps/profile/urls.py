from django.urls import path

from . import views

app_name = "profile"
urlpatterns = [
    path("", views.settings, name="settings"),
    path("privacy/", views.privacy, name="privacy"),
]
