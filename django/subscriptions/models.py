from django.conf import settings
from django.core.validators import MaxValueValidator
from django.db import models

from products.tasks import recalculate_tariff_orders


class Tariff(models.Model):
    name = models.CharField(max_length=100, verbose_name="Наименование тарифа")
    slug = models.SlugField(max_length=255, unique=True, verbose_name="Slug")
    discount_percent = models.PositiveIntegerField(default=0, validators=[MaxValueValidator(100)], verbose_name="Скидка")

    def __str__(self):
        return self.name

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.__discount_percent = self.discount_percent

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        if self.__discount_percent != self.discount_percent:
            from products.models import Orders
            from products.tasks import set_total_price
            recalculate_tariff_orders(self)
            self.__discount_percent = self.discount_percent



class UserSubscription(models.Model):
    slug = models.SlugField(max_length=255, unique=True, verbose_name="Slug")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="subscriptions", verbose_name="Пользователь")
    tariff = models.ForeignKey(Tariff, related_name="subscriptions", on_delete=models.CASCADE, verbose_name="Тариф")
    price = models.PositiveIntegerField(default=0, verbose_name="Цена")
    description = models.CharField(max_length=200, verbose_name="Описание")

    def __str__(self):
        return f"{self.user}"



