from rest_framework.routers import DefaultRouter
from subscriptions.views import SubscriptionViewSet, TariffViewSet



router = DefaultRouter()

router.register(r'subscriptions', SubscriptionViewSet, basename='subscription')
router.register(r'tariffs', TariffViewSet, basename='tariff')


urlpatterns = router.urls