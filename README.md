# OpenShop RESTful API

A Django REST Framework-based API for managing products in an e-commerce platform.

## Project Information

- **Python Version**: 3.10
- **Django Version**: 4.2 (LTS)
- **Framework**: Django REST Framework

## Features

### Implemented Criteria

#### ✅ Kriteria 1: Menyimpan Data Produk (Advanced - 4 pts)

- POST /products/ - Create new product
- Uses Django REST Framework Response
- Serializer with validation (is_valid)
- Returns 201 on success, 400 on invalid data

#### ✅ Kriteria 2: Menampilkan Data Produk (Advanced - 4 pts)

- GET /products - List all products
- GET /products/:id/ - Get product detail
- HATEOAS links implementation
- Returns 404 with "Not found." message when product doesn't exist

#### ✅ Kriteria 3: Mengubah Data Produk (Advanced - 4 pts)

- PUT /products/:id/ - Update product
- Uses serializer with validation
- Returns 200 on success, 400 on invalid data, 404 when not found

#### ✅ Kriteria 4: Menghapus Data Produk (Advanced - 4 pts)

- DELETE /products/:id/ - Soft delete product
- Uses status codes (204, 404)
- Soft delete implementation (is_delete field)
- Deleted products remain accessible via GET

#### ✅ Kriteria 5: Mencari Data Produk (Advanced - 4 pts)

- GET /products?name=keyword - Search by name (case-insensitive)
- GET /products?location=keyword - Search by location (case-insensitive)
- Returns products array
- HATEOAS links implementation

### Additional Features

- **Soft Delete**: Products are not permanently deleted
- **HATEOAS**: Hypermedia links in all responses
- **UUID Primary Keys**: Secure product identification
- **Comprehensive Validation**: Price, stock, discount, and SKU validation
- **Database Indexing**: Optimized queries for name, location, and is_delete fields

## Installation

### Prerequisites

- Python 3.10
- pip or pipenv

### Setup

1. Install dependencies:

```bash
pip install Django==4.2.* djangorestframework
```

Or using pipenv:

```bash
pipenv install
pipenv shell
```

1. Run migrations:

```bash
python manage.py migrate
```

1. Start the development server:

```bash
python manage.py runserver
```

The API will be available at `http://localhost:8000`

## API Endpoints

### Products

| Method | Endpoint | Description |
| -------- | ---------- | ------------- |
| GET | /products/ | List all active products |
| POST | /products/ | Create a new product |
| GET | /products/:id/ | Get product details (including soft-deleted) |
| PUT | /products/:id/ | Update a product |
| DELETE | /products/:id/ | Soft delete a product |
| GET | /products?name=keyword | Search by product name |
| GET | /products?location=keyword | Search by location |

### Request/Response Examples

#### Create Product (POST /products/)

Request:

```json
{
  "name": "Kelas Belajar Python",
  "sku": "DCD01",
  "description": "This is a sample description of the product.",
  "shop": "Dicoding",
  "location": "Bandung",
  "price": 1500000,
  "discount": 0,
  "category": "Course",
  "stock": 1000,
  "is_available": true,
  "picture": "https://example.com/image.jpg"
}
```

Response (201):

```json
{
  "id": "590f5c38-e7cf-45c9-8b0a-0937f7de6fa4",
  "name": "Kelas Belajar Python",
  "shop": "Dicoding",
  "price": 1500000,
  "sku": "DCD01",
  "description": "This is a sample description of the product.",
  "location": "Bandung",
  "discount": 0,
  "category": "Course",
  "stock": 1000,
  "is_available": true,
  "picture": "https://example.com/image.jpg",
  "is_delete": false,
  "_links": [
    {
      "rel": "self",
      "href": "/products",
      "action": "POST",
      "types": ["application/json"]
    },
    {
      "rel": "self",
      "href": "/products/590f5c38-e7cf-45c9-8b0a-0937f7de6fa4/",
      "action": "GET",
      "types": ["application/json"]
    },
    {
      "rel": "self",
      "href": "/products/590f5c38-e7cf-45c9-8b0a-0937f7de6fa4/",
      "action": "PUT",
      "types": ["application/json"]
    },
    {
      "rel": "self",
      "href": "/products/590f5c38-e7cf-45c9-8b0a-0937f7de6fa4/",
      "action": "DELETE",
      "types": ["application/json"]
    }
  ]
}
```

## Testing

### Unit Tests

Run Django unit tests:

```bash
python manage.py test products
```

### Integration Tests (Postman/Newman)

The project includes Postman collection for testing:

**For implementations WITH Soft Delete (Recommended):**

```bash
cd "[743] OpenShopAPITestCollectionAndEnvironment"
newman run "[743] OpenShop API Test With Soft Delete.postman_collection.json" \
  -e "OpenShop API Test With Soft Delete.postman_environment.json"
```

**For implementations WITHOUT Soft Delete:**

```bash
cd "[743] OpenShopAPITestCollectionAndEnvironment"
newman run "[743] OpenShop API Test Without Soft Delete.postman_collection.json" \
  -e "OpenShop API Test Without Soft Delete.postman_environment.json"
```

## Test Results

### Unit Tests: ✅ 7/7 Passed (100%)

### Integration Tests: ✅ 55/55 Assertions Passed (100%)

- All mandatory criteria tests passed
- All optional criteria tests passed
- HATEOAS implementation validated
- Soft delete functionality verified

## Project Structure

```text
openshop-restful-api/
├── openshop/              # Django project settings
│   ├── settings.py        # Project configuration
│   ├── urls.py           # Root URL configuration
│   ├── wsgi.py           # WSGI configuration
│   └── asgi.py           # ASGI configuration
├── products/              # Products app
│   ├── models.py         # Product model with soft delete
│   ├── serializers.py    # Product serializer with HATEOAS
│   ├── views.py          # API views (APIView-based)
│   ├── urls.py           # Products URL routing
│   ├── admin.py          # Django admin configuration
│   └── tests.py          # Unit tests
├── manage.py              # Django management script
├── Pipfile               # Python dependencies
├── db.sqlite3            # SQLite database
└── README.md             # This file
```

## Database Schema

### Product Model

| Field | Type | Description |
| ------- | ------ | ------------- |
| id | UUID | Primary key (auto-generated) |
| name | CharField(255) | Product name |
| sku | CharField(100) | Stock Keeping Unit (unique) |
| description | TextField | Product description |
| shop | CharField(255) | Shop name |
| location | CharField(255) | Product location |
| price | IntegerField | Product price |
| discount | IntegerField | Discount amount (default: 0) |
| category | CharField(100) | Product category |
| stock | IntegerField | Available stock |
| is_available | BooleanField | Availability status |
| picture | URLField | Product image URL |
| is_delete | BooleanField | Soft delete flag (default: False) |
| created_at | DateTimeField | Creation timestamp |
| updated_at | DateTimeField | Last update timestamp |

## Development

### Code Quality

- Follows Django and DRF best practices
- Type hints for improved code clarity
- Comprehensive docstrings
- Input validation at serializer level
- Proper HTTP status codes
- RESTful API design principles

### Best Practices Implemented

1. **Soft Delete**: Data preservation for audit trails
2. **UUID Primary Keys**: Security through obscurity
3. **HATEOAS**: Self-documenting API
4. **Serializer Validation**: Data integrity
5. **Database Indexing**: Query optimization
6. **Separation of Concerns**: Clean architecture

## Submission Checklist

- ✅ Uses Python 3.10
- ✅ Uses Django 4.2 LTS
- ✅ Contains Pipfile
- ✅ All API criteria implemented
- ✅ Tests passing 100%
- ✅ Soft delete implemented (Advanced level)
- ✅ HATEOAS implemented (Advanced level)
- ✅ Search functionality (Advanced level)
- ✅ Proper error handling with status codes
- ✅ Django REST Framework used throughout

## Author

Developed as a submission project for Dicoding's Back-End Pemula dengan Python course.

## License

This project is created for educational purposes.
