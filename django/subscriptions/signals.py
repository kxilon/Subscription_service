from django.db.models.signals import post_save
from django.dispatch import receiver


from subscriptions.models import Tariff
from subscriptions.tasks import recalculate_tariff_orders


@receiver(post_save, sender=Tariff)
def Tariff_total_price(sender, instance, created, **kwargs):
    if instance.old_discount_percent == instance.discount_percent:
        return
    recalculate_tariff_orders(instance)