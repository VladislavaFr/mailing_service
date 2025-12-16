from django.shortcuts import render
from django.utils import timezone
from mailings.models import Mailing
from clients.models import Client

# Главная страница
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

# Пример get_object для DetailView, чтобы автоматически обновлять статус
from django.views.generic.detail import DetailView

class MailingDetailView(DetailView):
    model = Mailing
    template_name = "mailings/mailing_detail.html"

    def get_object(self, queryset=None):
        obj = super().get_object(queryset)
        obj.update_status()  # пересчёт и сохранение статуса
        return obj
