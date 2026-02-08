from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import User
from payments.models import WorkerWallet

@receiver(post_save, sender=User)
def create_worker_wallet(sender, instance, created, **kwargs):
    if created and instance.role == "worker":
        WorkerWallet.objects.create(worker=instance)