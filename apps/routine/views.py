from django.contrib.auth.decorators import login_required
from django.shortcuts import render


ROUTINES = [
    {
        "slug": "wind-down",
        "title": "Ritual melepas hari",
        "duration": "20 menit",
        "description": "Turunkan ritme secara perlahan dengan merapikan ruang, meredupkan layar, lalu membaca ringan.",
        "steps": ["Redupkan lampu dan jauhkan layar.", "Siapkan air minum dan rapikan ruang.", "Baca beberapa halaman dengan santai."],
    },
    {
        "slug": "breathing",
        "title": "Napas menenangkan",
        "duration": "5 menit",
        "description": "Latihan napas berpandu dengan pola tarik, tahan, dan hembus yang nyaman.",
        "steps": ["Duduk atau berbaring dengan nyaman.", "Ikuti lingkaran napas di bawah.", "Berhenti kapan saja jika terasa tidak nyaman."],
    },
    {
        "slug": "soundscape",
        "title": "Suasana malam",
        "duration": "Sesuai kebutuhan",
        "description": "Suara lembut yang dibuat di perangkat untuk menemani waktu istirahat.",
        "steps": ["Atur volume perangkat ke tingkat rendah.", "Tekan putar untuk memulai suara ambient.", "Tekan jeda kapan saja."],
    },
]


@login_required
def index(request):
    return render(request, "routine/index.html", {"routines": ROUTINES})


@login_required
def detail(request, slug):
    routine = next((item for item in ROUTINES if item["slug"] == slug), None)
    if routine is None:
        from django.http import Http404
        raise Http404
    return render(request, "routine/detail.html", {"routine": routine})
