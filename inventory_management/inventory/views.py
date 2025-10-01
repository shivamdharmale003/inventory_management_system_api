from django.shortcuts import render
from . serializers import Product_Serializer
from rest_framework.decorators import api_view
from . models import Product
from rest_framework.response import Response
from rest_framework import status
from django.db.models import F

def index(request):
    return render(request, "index.html")

@api_view(["POST"])
def create_product(request):
    serializer = Product_Serializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({'msg': 'Data Created'}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(["GET"])
def get_all_products(request):
    product = Product.objects.all()
    serializer = Product_Serializer(product, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(["GET"])
def get_product_by_id(request, id):
    try:
        product = Product.objects.get(id = id)
        serializer = Product_Serializer(product)
        return Response(serializer.data, status=status.HTTP_200_OK)
    except Product.DoesNotExist:
        return Response({"error": "Product Not Found"}, status=status.HTTP_404_NOT_FOUND)

@api_view(["PUT"])
def full_update(request, id):
    try:
        product = Product.objects.get(id = id)
        serializer = Product_Serializer(product, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"msg": "Full Data Updated"}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    except Product.DoesNotExist:
        return Response({"error": "Product Not Found"}, status=status.HTTP_404_NOT_FOUND)

@api_view(["PATCH"])
def partial_update(request, id):
    try:
        product = Product.objects.get(id = id)
        serializer = Product_Serializer(product, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({"msg": "Partial Data Updated"}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    except Product.DoesNotExist:
        return Response({"error": "Product Not Found"}, status=status.HTTP_404_NOT_FOUND)

@api_view(["DELETE"])
def delete_product(request, id):
    try:
        product = Product.objects.get(id = id)
        product.delete()
        return Response({"msg": "Product Deleted"}, status=status.HTTP_200_OK)
    except Product.DoesNotExist:
        return Response({"error": "Product Not Found"}, status=status.HTTP_404_NOT_FOUND)

@api_view(["POST"])
def increase_stocks(request, id):
    try:
        product = Product.objects.get(id = id)
    except Product.DoesNotExist:
        return Response({"error": "Product Not Found"}, status=status.HTTP_404_NOT_FOUND)

    amount = request.data.get("amount")
    if amount is None or int(amount) < 0:
        return Response({"error": "Invalid amount"}, status=status.HTTP_400_BAD_REQUEST)

    product.stock_quantity += int(amount)
    product.save()
    serializer = Product_Serializer(product)
    return Response({"msg": "Stock increased", "stock_quantity": product.stock_quantity, "product": serializer.data})

@api_view(["POST"])
def decrease_stock(request, id):
    try:
        product = Product.objects.get(id = id)
    except Product.DoesNotExist:
        return Response({"error": "Product Not Found"}, status=status.HTTP_404_NOT_FOUND)

    amount = request.data.get("amount")
    if amount is None or int(amount) < 0:
        return Response({"error": "Invalid amount"}, status=status.HTTP_400_BAD_REQUEST)

    product.stock_quantity -= int(amount)
    product.save()
    serializer = Product_Serializer(product)
    return Response({"msg": "Stock Decreased", "stock_quantity": product.stock_quantity, "product": serializer.data})

@api_view(["GET"])
def low_stocks(request):
    products = Product.objects.filter(stock_quantity__lte=F("low_stock_threshold"))
    serializer = Product_Serializer(products, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)