from rest_framework import generics, viewsets
from django.shortcuts import render
from django.views.generic import ListView


from subscriptions.models import UserSubscription, Tariff
from subscriptions.serializers import SubscriptionSerializer, TariffSerializer


class SubscriptionViewSet(viewsets.ModelViewSet):
    queryset = UserSubscription.objects.all()
    serializer_class = SubscriptionSerializer


class TariffViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Tariff.objects.all()
    serializer_class = TariffSerializer

# class SubscriptionsAPIView(generics.ListAPIView):
#     queryset = UserSubscription.objects.all()
#     serializer_class = SubscriptionSerializer
