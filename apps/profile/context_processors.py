from .models import SleepPreference


def sleep_preference(request):
    preference = None
    if request.user.is_authenticated:
        preference = SleepPreference.objects.filter(user=request.user).first()
    return {"sleep_preference": preference}
