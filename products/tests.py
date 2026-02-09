"""
Tests for the products app.
"""

from typing import Any, Protocol, TypedDict, cast

from django.http import HttpResponse
from rest_framework.test import APITestCase
from products.models import Product


class TestProductCRUD(APITestCase):
    """Test CRUD operations for products."""

    class _HateoasLink(TypedDict):
        rel: str
        href: str
        action: str
        types: list[str]

    class _ProductRequired(TypedDict):
        id: str
        name: str
        shop: str
        price: int
        sku: str
        description: str
        location: str
        category: str
        stock: int
        is_available: bool
        picture: str

    class _ProductOptional(TypedDict, total=False):
        discount: int
        is_delete: bool

    class _ProductWithLinks(TypedDict):
        _links: list["TestProductCRUD._HateoasLink"]

    class _ProductResponse(_ProductRequired, _ProductOptional):
        pass

    class _ProductResponseWithLinks(
        _ProductRequired, _ProductOptional, _ProductWithLinks
    ):
        pass

    class _ProductListResponse(TypedDict):
        products: list["TestProductCRUD._ProductResponse"]

    class _ProductListResponseWithLinks(TypedDict):
        products: list["TestProductCRUD._ProductResponseWithLinks"]

    class _DataResponse(Protocol):
        data: Any

    @staticmethod
    def _data(response: HttpResponse) -> Any:
        if not hasattr(response, "data"):
            raise AssertionError("Response does not expose a 'data' attribute.")
        data_response = cast(TestProductCRUD._DataResponse, response)
        return data_response.data

    @classmethod
    def _data_as_product(
        cls, response: HttpResponse
    ) -> "TestProductCRUD._ProductResponse":
        return cast(TestProductCRUD._ProductResponse, cls._data(response))

    @classmethod
    def _data_as_list(
        cls, response: HttpResponse
    ) -> "TestProductCRUD._ProductListResponse":
        return cast(TestProductCRUD._ProductListResponse, cls._data(response))

    @classmethod
    def _data_as_list_with_links(
        cls, response: HttpResponse
    ) -> "TestProductCRUD._ProductListResponseWithLinks":
        return cast(TestProductCRUD._ProductListResponseWithLinks, cls._data(response))

    @classmethod
    def _data_as_product_with_links(
        cls, response: HttpResponse
    ) -> "TestProductCRUD._ProductResponseWithLinks":
        return cast(TestProductCRUD._ProductResponseWithLinks, cls._data(response))

    def setUp(self):
        """Set up test client and sample data."""
        self.product_data = {
            "name": "Test Product",
            "sku": "TEST001",
            "description": "A test product",
            "shop": "Test Shop",
            "location": "Test Location",
            "price": 100000,
            "discount": 0,
            "category": "Test",
            "stock": 10,
            "is_available": True,
            "picture": "https://example.com/image.jpg",
        }

    def test_create_product(self):
        """Test creating a product."""
        response = self.client.post("/products/", self.product_data, format="json")
        assert response.status_code == 201
        data = self._data_as_product(response)
        assert data["name"] == "Test Product"

    def test_list_products(self):
        """Test listing products."""
        product = Product.objects.create(**self.product_data)
        response = self.client.get("/products/")
        assert response.status_code == 200
        data = self._data_as_list_with_links(response)
        assert len(data["products"]) == 1

        # Verify HATEOAS links
        product_data = data["products"][0]
        links = product_data["_links"]
        assert {link["action"] for link in links} == {"POST", "GET", "PUT", "DELETE"}

        # Verify all links have correct structure
        for link in links:
            assert link["rel"] == "self"
            assert "application/json" in link["types"]

        # Verify href contains product ID for detail operations
        product_id = str(product.id)
        detail_links = [
            link for link in links if link["action"] in {"GET", "PUT", "DELETE"}
        ]
        for link in detail_links:
            assert (
                product_id in link["href"]
            ), f"Expected {product_id} in {link['href']}"

    def test_get_product_detail(self):
        """Test getting product detail."""
        product = Product.objects.create(**self.product_data)
        response = self.client.get(f"/products/{product.id}/")
        assert response.status_code == 200
        data = self._data_as_product_with_links(response)
        assert data["name"] == "Test Product"

        # Verify HATEOAS links
        links = data["_links"]
        assert {link["action"] for link in links} == {"POST", "GET", "PUT", "DELETE"}

        # Verify all links have correct structure
        product_id = str(product.id)
        for link in links:
            assert link["rel"] == "self"
            assert "application/json" in link["types"]

        # Verify href contains product ID for detail operations
        detail_links = [
            link for link in links if link["action"] in {"GET", "PUT", "DELETE"}
        ]
        for link in detail_links:
            assert (
                product_id in link["href"]
            ), f"Expected {product_id} in {link['href']}"
            assert link["href"].endswith(f"/products/{product_id}/")

        # Verify POST link points to collection
        post_link = next(link for link in links if link["action"] == "POST")
        assert post_link["href"].endswith("/products")

    def test_update_product(self):
        """Test updating a product."""
        product = Product.objects.create(**self.product_data)
        update_data = {
            "name": "Updated Product",
            "sku": "TEST001",
            "description": "Updated description",
            "shop": "Test Shop",
            "location": "Test Location",
            "price": 150000,
            "discount": 10000,
            "category": "Test",
            "stock": 20,
            "is_available": True,
            "picture": "https://example.com/updated.jpg",
        }
        response = self.client.put(
            f"/products/{product.id}/",
            update_data,
            format="json",
        )
        assert response.status_code == 200
        data = self._data_as_product(response)
        assert data["name"] == "Updated Product"
        assert data["price"] == 150000
        assert data["stock"] == 20

    def test_delete_product(self):
        """Test deleting a product (soft delete)."""
        product = Product.objects.create(**self.product_data)
        response = self.client.delete(f"/products/{product.id}/")
        assert response.status_code == 204

        # Verify soft delete
        product.refresh_from_db()
        assert product.is_delete is True

    def test_search_by_name(self):
        """Test searching products by name."""
        Product.objects.create(**self.product_data)
        response = self.client.get("/products?name=Test")
        assert response.status_code == 200
        data = self._data_as_list(response)
        assert len(data["products"]) == 1

    def test_search_by_location(self):
        """Test searching products by location."""
        Product.objects.create(**self.product_data)
        response = self.client.get("/products?location=Test")
        assert response.status_code == 200
        data = self._data_as_list(response)
        assert len(data["products"]) == 1
