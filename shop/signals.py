from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import Order

@receiver(post_save, sender=User)
def create_user_cart(sender, instance, created, **kwargs):
    """
    Automatically initializes an empty Order (serving as a Cart)
    whenever a new User is created.
    """
    if created:
        Order.objects.create(user=instance, is_completed=False)
