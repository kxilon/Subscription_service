from django.contrib import admin

from subscriptions.models import UserSubscription, Tariff

class UserSubscriptionAdmin(admin.ModelAdmin):
    list_display = ("user",)
    prepopulated_fields = {"slug": ("user",)}

class TariffAdmin(admin.ModelAdmin):
    list_display = ("name",)
    prepopulated_fields = {"slug": ("name",)}



admin.site.register(UserSubscription, UserSubscriptionAdmin)
admin.site.register(Tariff, TariffAdmin)
