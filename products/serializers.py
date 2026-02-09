"""
Serializers for the products app.
"""

from rest_framework import serializers
from .models import Product


class ProductSerializer(serializers.ModelSerializer):
    """
    Serializer for Product model with HATEOAS links support.
    """

    _links = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = [
            "id",
            "name",
            "sku",
            "description",
            "shop",
            "location",
            "price",
            "discount",
            "category",
            "stock",
            "is_available",
            "picture",
            "is_delete",
            "_links",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]

    def get__links(self, obj):
        """
        Generate HATEOAS links for the product resource.
        """
        request = self.context.get("request")
        if request is None:
            return []

        base_url = request.build_absolute_uri("/products")
        detail_url = request.build_absolute_uri(f"/products/{obj.id}/")

        return [
            {
                "rel": "self",
                "href": base_url,
                "action": "POST",
                "types": ["application/json"],
            },
            {
                "rel": "self",
                "href": detail_url,
                "action": "GET",
                "types": ["application/json"],
            },
            {
                "rel": "self",
                "href": detail_url,
                "action": "PUT",
                "types": ["application/json"],
            },
            {
                "rel": "self",
                "href": detail_url,
                "action": "DELETE",
                "types": ["application/json"],
            },
        ]

    def validate_price(self, value):
        """Validate that price is a positive integer."""
        if value < 0:
            raise serializers.ValidationError("Price must be a positive integer.")
        return value

    def validate_stock(self, value):
        """Validate that stock is a non-negative integer."""
        if value < 0:
            raise serializers.ValidationError("Stock must be a non-negative integer.")
        return value

    def validate_discount(self, value):
        """Validate that discount is a non-negative integer."""
        if value < 0:
            raise serializers.ValidationError(
                "Discount must be a non-negative integer."
            )
        return value

    def validate_sku(self, value):
        """Validate that SKU is unique."""
        instance = self.instance
        queryset = Product.objects.filter(sku=value)
        if instance:
            queryset = queryset.exclude(pk=instance.pk)
        if queryset.exists():
            raise serializers.ValidationError("SKU must be unique.")
        return value
