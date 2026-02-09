"""
Views for the products app implementing CRUD operations with HATEOAS.
"""

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Product
from .serializers import ProductSerializer


class ProductListCreateView(APIView):
    """
    API view for listing and creating products.
    GET /products - List all products (with optional search)
    POST /products - Create a new product
    """

    def get(self, request, *args, **kwargs):
        """
        Get list of products with optional search by name or location.
        Query parameters:
        - name: Search by product name (case-insensitive substring match)
        - location: Search by location (case-insensitive substring match)
        """
        queryset = Product.objects.filter(is_delete=False)

        # Search by name
        name = request.query_params.get("name", None)
        if name:
            queryset = queryset.filter(name__icontains=name)

        # Search by location
        location = request.query_params.get("location", None)
        if location:
            queryset = queryset.filter(location__icontains=location)

        serializer = ProductSerializer(
            queryset, many=True, context={"request": request}
        )

        return Response({"products": serializer.data}, status=status.HTTP_200_OK)

    def post(self, request, *args, **kwargs):
        """Create a new product."""
        serializer = ProductSerializer(data=request.data, context={"request": request})

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProductDetailView(APIView):
    """
    API view for retrieving, updating, and deleting individual products.
    GET /products/:id/ - Get product details
    PUT /products/:id/ - Update a product
    DELETE /products/:id/ - Delete a product (soft delete)
    """

    def get(self, request, product_id, *args, **kwargs):
        """Get details of a specific product."""
        try:
            product = Product.objects.get(id=product_id)
        except Product.DoesNotExist:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)

        serializer = ProductSerializer(product, context={"request": request})

        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, product_id, *args, **kwargs):
        """Update a product."""
        try:
            product = Product.objects.get(id=product_id, is_delete=False)
        except Product.DoesNotExist:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)

        serializer = ProductSerializer(
            product, data=request.data, context={"request": request}
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, product_id, *args, **kwargs):
        """Delete a product (soft delete)."""
        try:
            product = Product.objects.get(id=product_id, is_delete=False)
        except Product.DoesNotExist:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)

        # Soft delete: mark as deleted instead of removing
        product.is_delete = True
        product.save()

        return Response(status=status.HTTP_204_NO_CONTENT)
