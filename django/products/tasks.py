import json
import os
from decimal import Decimal

import redis
from django.db import transaction
from django.db.models import F





def set_total_price(order_id, *args, **kwargs):
    from products.models import Orders
    with transaction.atomic():
        order = Orders.objects.select_for_update().select_related('subscription__tariff', 'product').filter(id=order_id).annotate(
            annotated_price=F('product__price') * F('amount') - (F('product__price') * F('amount') * F('subscription__tariff__discount_percent') / Decimal('100'))
                    ).first()

        if not order:
            return

        order.total_price = order.annotated_price
        order.updated_total_price = True
        order.save(update_fields=['total_price'])


def order_notify(instance):
    redis_host = os.getenv("REDIS_HOST")
    redis_port = int(os.getenv("REDIS_PORT"))
    r = redis.Redis(host=redis_host, port=redis_port, decode_responses=True)

    message = json.dumps({
        "user_id": instance.user.id,
        "text": "Вам пришёл новый заказ!"
    })

    r.publish("new_orders", message)