from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import JournalEntryForm
from .models import JournalEntry


@login_required
def index(request):
    entries = JournalEntry.objects.filter(user=request.user)
    return render(request, "journal/index.html", {"entries": entries})


@login_required
def create(request):
    form = JournalEntryForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        entry = form.save(commit=False)
        entry.user = request.user
        entry.save()
        messages.success(request, "Jurnalmu berhasil disimpan.")
        return redirect("journal:detail", pk=entry.pk)
    return render(request, "journal/form.html", {"form": form, "title": "Catatan baru"})


@login_required
def detail(request, pk):
    entry = get_object_or_404(JournalEntry, pk=pk, user=request.user)
    return render(request, "journal/detail.html", {"entry": entry})


@login_required
def edit(request, pk):
    entry = get_object_or_404(JournalEntry, pk=pk, user=request.user)
    form = JournalEntryForm(request.POST or None, instance=entry)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Perubahan jurnal tersimpan.")
        return redirect("journal:detail", pk=entry.pk)
    return render(request, "journal/form.html", {"form": form, "title": "Edit jurnal", "entry": entry})


@login_required
def delete(request, pk):
    entry = get_object_or_404(JournalEntry, pk=pk, user=request.user)
    if request.method == "POST":
        entry.delete()
        messages.success(request, "Catatan jurnal dihapus.")
        return redirect("journal:index")
    return render(request, "journal/delete.html", {"entry": entry})
