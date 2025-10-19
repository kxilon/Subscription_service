from rest_framework import serializers

from subscriptions.models import UserSubscription


class SubscriptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserSubscription
        fields = ('user', 'tariff', 'price')