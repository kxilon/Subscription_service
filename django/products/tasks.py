from decimal import Decimal

from django.db import transaction
from django.db.models import F, ExpressionWrapper, DecimalField





def set_total_price(order_id):
    from products.models import Orders
    with transaction.atomic():
        order = Orders.objects.select_for_update().select_related('subscription__tariff', 'product').filter(id=order_id).annotate(
            annotated_price=F('product__price') * F('amount') - (F('product__price') * F('amount') * F('subscription__tariff__discount_percent') / Decimal('100'))
                    ).first()

        if not order:
            return

        order.total_price = order.annotated_price
        order.save(update_fields=['total_price'], updated_total_price=True)


def recalculate_tariff_orders(tariff):
    from products.models import Orders

    with transaction.atomic():
        orders = Orders.objects.select_for_update().select_related('subscription__tariff', 'product').filter(subscription__tariff=tariff).annotate(
                annotated_price=F('product__price') * F('amount') - (F('product__price') * F('amount') * F('subscription__tariff__discount_percent') / Decimal('100')))

        for order in orders:
            order.total_price = order.annotated_price
            order.save(update_fields=['total_price'], updated_total_price=True)