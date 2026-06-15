from django.contrib import admin
from django.urls import path
from .views import *

urlpatterns = [
    path("", home, name="home"),
    path("product/", product, name="product"),
    path("search/", search, name="search"),
    path("cart/", cart, name="cart"),
    path('add-to-cart/<int:product_id>/',add_to_cart, name='add_to_cart'),
    path('remove-from-cart/<int:product_id>/', remove_from_cart, name='remove_from_cart'),

]
