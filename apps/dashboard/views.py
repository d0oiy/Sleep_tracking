from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.utils import timezone

from apps.journal.models import JournalEntry
from apps.profile.models import SleepPreference
from apps.tracking.models import SleepSession


@login_required
def home(request):
    latest = SleepSession.objects.filter(user=request.user, ended_at__isnull=False).first()
    recent_mood = JournalEntry.objects.filter(user=request.user).first()
    preference, _ = SleepPreference.objects.get_or_create(user=request.user)
    active_session = SleepSession.objects.filter(user=request.user, ended_at__isnull=True).first()
    return render(
        request,
        "dashboard/home.html",
        {
            "latest": latest,
            "recent_mood": recent_mood,
            "preference": preference,
            "active_session": active_session,
            "today": timezone.localdate(),
        },
    )
