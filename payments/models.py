from django.db import models
from accounts.models import User

class WorkerWallet(models.Model):
    worker = models.OneToOneField(User, on_delete=models.CASCADE)
    balance = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return f"{self.worker.email} - ₦{self.balance}"