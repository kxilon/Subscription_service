from django.contrib import admin

from products.models import Products, Orders

admin.site.register(Products)
admin.site.register(Orders)
