from django.db import models
from django.utils import timezone
from clients.models import Client

STATUS_CHOICES = [
    ("Создана", "Создана"),
    ("Запущена", "Запущена"),
    ("Завершена", "Завершена"),
]

class Mailing(models.Model):
    message = models.TextField()
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Создана")
    recipients = models.ManyToManyField(Client, related_name="mailings")

    def update_status(self):
        now = timezone.now()
        new_status = self.status
        if now < self.start_time:
            new_status = "Создана"
        elif self.start_time <= now <= self.end_time:
            new_status = "Запущена"
        else:
            new_status = "Завершена"
        if self.status != new_status:
            self.status = new_status
            self.save()

    def __str__(self):
        return f"Mailing {self.id} - {self.status}"
