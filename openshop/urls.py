"""
URL configuration for openshop project.
"""

from django.urls import path, include

urlpatterns = [
    path("", include("products.urls")),
]
