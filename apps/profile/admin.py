from django.contrib import admin

from .models import SleepPreference


@admin.register(SleepPreference)
class SleepPreferenceAdmin(admin.ModelAdmin):
    list_display = ("user", "target_hours", "bedtime", "reminder_enabled")
