from django.db.models import Max
from django.shortcuts import render, get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Product, Order
from .serializers import ProductInfoSerializer, ProductSerializer, OrderSerializer
from rest_framework import generics

# Create your views here.
# @api_view(['GET'])
# def get_products(request):
#     products = Product.objects.all()
#     serializer = ProductSerializer(products, many=True)
#     return Response(serializer.data)

# @api_view(['GET'])
# def get_product(request, pk):
#     product = get_object_or_404(Product, pk=pk)
#     serializer = ProductSerializer(product)
#     return Response(serializer.data)

# @api_view(['GET'])
# def get_orders(request):
#     orders = Order.objects.all().prefetch_related('items__product')
#     serializer = OrderSerializer(orders, many=True)
#     return Response(serializer.data)

# @api_view(['GET'])
# def get_order(request, order_id):
#     order = get_object_or_404(Order, order_id=order_id)
#     serializer = OrderSerializer(order)
#     return Response(serializer.data)

# @api_view(['GET'])
# def get_product_info(request):
#     products = Product.objects.all()
#     serializer = ProductInfoSerializer({
#         'products': products,
#         'count': products.count(),
#         'max_price': products.aggregate(max_price=Max('price'))['max_price']
#     })
#     return Response(serializer.data)

class ProductList(generics.ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

class ProductDetail(generics.RetrieveAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

class OrderList(generics.ListAPIView):
    lookup_field = 'order_id'
    queryset = Order.objects.all().prefetch_related('items__product')
    serializer_class = OrderSerializer

class OrderDetail(generics.RetrieveAPIView):
    lookup_field = 'order_id'
    queryset = Order.objects.all().prefetch_related('items__product')
    serializer_class = OrderSerializer
