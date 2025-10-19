from rest_framework import generics
from django.shortcuts import render
from django.views.generic import ListView

from subscriptions.models import UserSubscription
from subscriptions.serializers import SubscriptionSerializer


class SubscriptionsAPIView(generics.ListAPIView):
    queryset = UserSubscription.objects.all()
    serializer_class = SubscriptionSerializer
