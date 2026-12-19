from django.contrib import admin
from django.urls import include, path
from django.views.generic import TemplateView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("apps.accounts.urls")),
    path("dashboard/", include("apps.dashboard.urls")),
    path("tracking/", include("apps.tracking.urls")),
    path("journal/", include("apps.journal.urls")),
    path("routine/", include("apps.routine.urls")),
    path("insights/", include("apps.insights.urls")),
    path("profile/", include("apps.profile.urls")),
]

handler404 = "config.views.not_found"
