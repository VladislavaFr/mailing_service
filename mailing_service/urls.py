from django.contrib import admin
from django.urls import path
from django.shortcuts import render
from django.utils import timezone

from mailings.models import Mailing
from clients.models import Client

def home(request):
    now = timezone.now()
    return render(request, "home.html", {
        "total": Mailing.objects.count(),
        "active": Mailing.objects.filter(
            start_time__lte=now,
            end_time__gte=now,
            status="Запущена"
        ).count(),
        "clients": Client.objects.count(),
    })

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", home),
]