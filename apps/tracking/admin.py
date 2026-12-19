from django.contrib import admin

from .models import SleepSession


@admin.register(SleepSession)
class SleepSessionAdmin(admin.ModelAdmin):
    list_display = ("user", "started_at", "ended_at")
    list_filter = ("started_at",)
    search_fields = ("user__username",)
