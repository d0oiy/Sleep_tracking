from django.contrib import messages
from django.contrib.auth import login
from django.shortcuts import redirect, render
from django.views.generic import CreateView
from django.urls import reverse_lazy

from .forms import RegisterForm


def landing(request):
    if request.user.is_authenticated:
        return redirect("dashboard:home")
    return render(request, "authentication/landing.html")


class RegisterView(CreateView):
    form_class = RegisterForm
    template_name = "authentication/register.html"
    success_url = reverse_lazy("dashboard:home")

    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object, backend="django.contrib.auth.backends.ModelBackend")
        messages.success(self.request, "Akunmu siap. Selamat datang di SOMNIA.")
        return response
