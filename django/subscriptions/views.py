from rest_framework import viewsets

from rest_framework.permissions import IsAuthenticated, AllowAny

from subscriptions.models import UserSubscription, Tariff
from subscriptions.serializers import SubscriptionSerializer, TariffSerializer


class SubscriptionViewSet(viewsets.ModelViewSet):
    serializer_class = SubscriptionSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            return UserSubscription.objects.all()
        return UserSubscription.objects.filter(user=user)


class TariffViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Tariff.objects.all()
    serializer_class = TariffSerializer

    permission_classes = [AllowAny]


