from decimal import Decimal

from django.db import transaction
from django.db.models import F


def recalculate_tariff_orders(tariff):
    from products.models import Orders

    with transaction.atomic():
        orders = list(Orders.objects.select_for_update().select_related('subscription__tariff', 'product').filter(subscription__tariff=tariff).annotate(
                annotated_price=F('product__price') * F('amount') - (F('product__price') * F('amount') * F('subscription__tariff__discount_percent') / Decimal('100'))))

        for order in orders:
            order.total_price = order.annotated_price
            order.updated_total_price = True

        Orders.objects.bulk_update(orders, ['total_price'])