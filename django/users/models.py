from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    phone = models.CharField(unique=True, max_length=20, null=True, blank=True)
    telegram_id = models.BigIntegerField(unique=True, blank=True, null=True)

    def __str__(self):
        return self.get_username()