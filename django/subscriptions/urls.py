from django.urls import path

from subscriptions import views

urlpatterns = [
    path('', views.ShowSubscriptions.as_view(), name="subscription")
]