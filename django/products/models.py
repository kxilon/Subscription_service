import json
import os

import redis
from django.conf import settings
from django.db import models

from products.tasks import set_total_price
from subscriptions.models import UserSubscription


class Products(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.__price = self.price

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        if self.__price != self.price:
            for order in self.orders.all():
                set_total_price(order.id)
            self.__price = self.price




class Orders(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="orders", verbose_name="Пользователь")
    product = models.ForeignKey(Products, on_delete=models.CASCADE, related_name='orders')
    amount = models.PositiveIntegerField(default=1)
    subscription = models.ForeignKey(UserSubscription, on_delete=models.CASCADE, related_name='orders')
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #{self.id} — {self.product.name}"


    def save(self, *args, updated_total_price=False, **kwargs):
        is_new = self.pk is None

        super().save(*args, **kwargs)
        if not updated_total_price:
            set_total_price(self.id)

        if is_new:
            self.order_notify()


    def order_notify(self):
        redis_host = os.getenv("REDIS_HOST")
        redis_port = int(os.getenv("REDIS_PORT"))
        r = redis.Redis(host=redis_host, port=redis_port, decode_responses=True)

        message = json.dumps({
            "user_id": self.user.id,
            "text": "Вам пришёл новый заказ!"
        })

        r.publish("new_orders", message)



    # def set_total_price(self):
    #     product_price = self.product.price
    #     discount = 1 - self.subscription.tariff.discount_percent / 100
    #     total_price = product_price * self.amount * discount
    #
    #     self.total_price = total_price
    #
    # def save(self, *args, **kwargs):
    #     self.set_total_price()



