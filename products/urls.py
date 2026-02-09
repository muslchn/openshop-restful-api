"""
URL configuration for the products app.
"""

from django.urls import path
from .views import ProductListCreateView, ProductDetailView

app_name = "products"

urlpatterns = [
    # List and create products
    path("products/", ProductListCreateView.as_view(), name="product-list-create"),
    path(
        "products", ProductListCreateView.as_view(), name="product-list-create-noslash"
    ),
    # Detail, update, and delete products
    path(
        "products/<str:product_id>/", ProductDetailView.as_view(), name="product-detail"
    ),
    path(
        "products/<str:product_id>",
        ProductDetailView.as_view(),
        name="product-detail-noslash",
    ),
]
