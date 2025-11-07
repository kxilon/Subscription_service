from django.contrib import admin

from subscriptions.models import UserSubscription, Tariff

class UserSubscriptionAdmin(admin.ModelAdmin):
    list_display = ("user",)

class TariffAdmin(admin.ModelAdmin):
    list_display = ("name",)



admin.site.register(UserSubscription, UserSubscriptionAdmin)
admin.site.register(Tariff, TariffAdmin)
