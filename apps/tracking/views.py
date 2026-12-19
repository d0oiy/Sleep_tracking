from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import SessionNoteForm
from .models import SleepSession


@login_required
def index(request):
    sessions = SleepSession.objects.filter(user=request.user)
    active = sessions.filter(ended_at__isnull=True).first()
    return render(request, "tracking/index.html", {"sessions": sessions, "active": active})


@login_required
def start(request):
    if request.method != "POST":
        return redirect("tracking:index")
    if SleepSession.objects.filter(user=request.user, ended_at__isnull=True).exists():
        messages.info(request, "Sesi tidurmu masih aktif.")
    else:
        SleepSession.objects.create(user=request.user)
        messages.success(request, "Sesi tidur dimulai. Istirahatlah dengan nyaman.")
    return redirect("tracking:index")


@login_required
def finish(request, pk):
    if request.method != "POST":
        return redirect("tracking:index")
    session = get_object_or_404(SleepSession, pk=pk, user=request.user, ended_at__isnull=True)
    form = SessionNoteForm(request.POST, instance=session)
    if form.is_valid():
        session = form.save(commit=False)
        session.ended_at = timezone.now()
        session.save()
        messages.success(request, "Sesi tidur tersimpan.")
        return redirect("tracking:detail", pk=session.pk)
    return render(request, "tracking/finish.html", {"session": session, "form": form})


@login_required
def detail(request, pk):
    session = get_object_or_404(SleepSession, pk=pk, user=request.user)
    return render(request, "tracking/detail.html", {"session": session})
