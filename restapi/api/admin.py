from django.contrib import admin
from .models import Product, Order, OrderItem

MODELS = [Product, Order, OrderItem]

for model in MODELS:
    admin.site.register(model)
