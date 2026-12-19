from datetime import timedelta

from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.shortcuts import render
from django.utils import timezone

from apps.journal.models import JournalEntry
from apps.profile.models import SleepPreference
from apps.tracking.models import SleepSession


@login_required
def home(request):
    today = timezone.localdate()
    period = request.GET.get("period", "week")
    days = 30 if period == "month" else 7
    start_date = today - timedelta(days=days - 1)
    sessions = SleepSession.objects.filter(
        user=request.user,
        ended_at__isnull=False,
        started_at__date__gte=start_date,
        started_at__date__lte=today,
    )
    recorded_sessions = list(sessions)
    daily = []
    for offset in range(days):
        date = start_date + timedelta(days=offset)
        day_sessions = [s for s in recorded_sessions if timezone.localtime(s.started_at).date() == date]
        minutes = round(sum(s.duration.total_seconds() / 60 for s in day_sessions if s.duration))
        daily.append({"date": date, "minutes": minutes})
    average_minutes = round(sum(day["minutes"] for day in daily if day["minutes"]) / max(1, sum(bool(day["minutes"]) for day in daily)))
    peak_minutes = max((day["minutes"] for day in daily), default=0)
    for day in daily:
        day["width"] = round(day["minutes"] / peak_minutes * 100) if peak_minutes else 0
    journal = JournalEntry.objects.filter(
        user=request.user,
        entry_date__gte=start_date,
        entry_date__lte=today,
    )
    mood_counts = journal.values("mood").annotate(total=Count("id")).order_by("-total")
    mood_labels = dict(JournalEntry.MOOD_CHOICES)
    moods = [{"label": mood_labels[item["mood"]], "total": item["total"]} for item in mood_counts]
    duration_by_date = {}
    for session in recorded_sessions:
        sleep_date = timezone.localtime(session.ended_at).date()
        duration_by_date.setdefault(sleep_date, []).append(session.duration.total_seconds() / 60)
    durations_by_mood = {}
    for entry in journal:
        if entry.entry_date in duration_by_date:
            durations_by_mood.setdefault(entry.mood, []).extend(duration_by_date[entry.entry_date])
    mood_sleep_summary = [
        {
            "label": mood_labels[mood],
            "average_hours": round(sum(minutes) / len(minutes) / 60, 1),
            "sessions": len(minutes),
        }
        for mood, minutes in sorted(durations_by_mood.items(), key=lambda item: (-len(item[1]), item[0]))
    ]
    preference, _ = SleepPreference.objects.get_or_create(user=request.user)
    preferred_minutes = preference.bedtime.hour * 60 + preference.bedtime.minute
    on_schedule = 0
    for session in recorded_sessions:
        bedtime = timezone.localtime(session.started_at).time()
        bedtime_minutes = bedtime.hour * 60 + bedtime.minute
        difference = abs(bedtime_minutes - preferred_minutes)
        if min(difference, 1440 - difference) <= 60:
            on_schedule += 1
    context = {
        "period": period,
        "days": days,
        "daily": daily,
        "average_minutes": average_minutes,
        "sessions_count": sessions.count(),
        "moods": moods,
        "journal_count": journal.count(),
        "mood_sleep_summary": mood_sleep_summary,
        "bedtime_consistency": round(on_schedule / len(recorded_sessions) * 100) if recorded_sessions else None,
        "bedtime_consistency_count": on_schedule,
        "preferred_bedtime": preference.bedtime,
    }
    return render(request, "insights/home.html", context)
