from django.core.validators import MaxValueValidator
from django.db import models

class Tariff(models.Model):
    name = models.CharField(max_length=100, verbose_name="Наименование тарифа")
    slug = models.SlugField(max_length=255, unique=True, verbose_name="Slug")
    discount_percent = models.PositiveIntegerField(default=0, validators=[MaxValueValidator(100)], verbose_name="Скидка")

    def __str__(self):
        return self.name



class UserSubscription(models.Model):
    slug = models.SlugField(max_length=255, unique=True, verbose_name="Slug")
    user = models.CharField(max_length=100, verbose_name="Пользователь")
    tariff = models.ForeignKey(Tariff, related_name="tariff", on_delete=models.CASCADE, verbose_name="Тариф")
    price = models.PositiveIntegerField(default=0, verbose_name="Цена")
    description = models.CharField(max_length=200, verbose_name="Описание")

    def __str__(self):
        return self.user



