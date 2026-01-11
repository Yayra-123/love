

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Song
from .forms import SongForm


@login_required
def home(request):
    songs = Song.objects.all().order_by("-added_at")
    return render(request, "pages/home.html", {"songs": songs})


@login_required
def deconnection(request):
    return render(request, "pages/logout.html")


@login_required
def add_song(request):
    form = SongForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("home")
    return render(request, "pages/add_song.html", {"form": form})
