from django.urls import path


from subscriptions import views

app_name = 'subscriptions'

urlpatterns = [
    path('', views.SubscriptionsAPIView.as_view(), name="subscription")
]