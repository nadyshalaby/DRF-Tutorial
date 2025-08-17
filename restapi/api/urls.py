from django.urls import path
from . import views

urlpatterns = [
    path('products/', views.get_products, name='get_products'),
    path('products/<int:pk>/', views.get_product, name='get_product'),
    path('orders/', views.get_orders, name='get_orders'),
    path('orders/<uuid:order_id>/', views.get_order, name='get_order'),
    path('products/info/', views.get_product_info, name='get_product_info'),
]