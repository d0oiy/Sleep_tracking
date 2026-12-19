from django.contrib import messages
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import ProfileForm, SleepPreferenceForm
from .models import SleepPreference


@login_required
def settings(request):
    preference, _ = SleepPreference.objects.get_or_create(user=request.user)
    profile_form = ProfileForm(request.POST or None, instance=request.user, prefix="profile")
    preference_form = SleepPreferenceForm(request.POST or None, instance=preference, prefix="sleep")
    if request.method == "POST" and profile_form.is_valid() and preference_form.is_valid():
        profile_form.save()
        preference_form.save()
        messages.success(request, "Profil dan preferensi tidur diperbarui.")
        return redirect("profile:settings")
    return render(
        request,
        "profile/settings.html",
        {"profile_form": profile_form, "preference_form": preference_form},
    )


@login_required
def privacy(request):
    return render(request, "profile/privacy.html")
