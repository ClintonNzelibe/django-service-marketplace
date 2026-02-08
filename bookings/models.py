from django.db import models
from django.conf import settings
from services.models import Service

class Booking(models.Model):
    STATUS_CHOICES = (
        ("pending", "Pending"),
        ("accepted", "Accepted"),
        ("completed", "Completed"),
        ("canceled", "Canceled"),
    )

    customer = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        related_name="customer_bookings", 
        on_delete=models.CASCADE
    )
    worker = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        related_name="worker_bookings", 
        on_delete=models.SET_NULL, 
        null=True, blank=True
    )
    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Booking #{self.id} - {self.service.name} ({self.status})"