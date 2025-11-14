from django.db.models.signals import post_save
from django.dispatch import receiver

from products.models import Orders, Products
from products.tasks import set_total_price, order_notify


@receiver(post_save, sender=Orders)
def Order_total_price(sender, instance, created, **kwargs):
    if created:
        order_notify(instance)

    if getattr(instance, "updated_total_price", False):
        return
    if instance.old_product_id == instance.product_id and instance.old_amount == instance.amount and instance.old_subscription_id == instance.subscription_id:
        return
    set_total_price(instance.id)


@receiver(post_save, sender=Products)
def Product_total_price(sender, instance, created, **kwargs):
    if instance.old_price == instance.price:
        return
    for order in instance.orders.all():
        set_total_price(order.id)





