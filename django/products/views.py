from django.shortcuts import render
from rest_framework import viewsets

from products.models import Products, Orders
from products.serializers import ProductSerializer, OrderSerializer


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Products.objects.all()
    serializer_class = ProductSerializer


class OrderViewSet(viewsets.ModelViewSet):
    queryset = Orders.objects.all() #.select_related('user', 'subscription', 'product')
    serializer_class = OrderSerializer
