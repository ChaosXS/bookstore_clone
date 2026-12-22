from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from .models import Category


class CatalogAccessTests(APITestCase):
    def setUp(self):
        User = get_user_model()
        self.user = User.objects.create_user(username="customer")
        self.staff = User.objects.create_user(username="staff", is_staff=True)
        self.category = Category.objects.create(title="Test", slug="test")

    def test_catalog_is_public_read_only(self):
        self.assertEqual(self.client.get("/api/v1/category/").status_code, 200)
        self.assertEqual(self.client.get("/api/v1/product/").status_code, 200)
        self.client.force_authenticate(self.user)
        self.assertEqual(self.client.post("/api/v1/category/", {"title": "New", "slug": "new"}, format="json").status_code, 403)
        self.assertEqual(self.client.post("/api/v1/product/", {"title": "New", "price": 100, "categories_id": [self.category.id]}, format="json").status_code, 403)

    def test_staff_can_create_product(self):
        self.client.force_authenticate(self.staff)
        self.assertEqual(self.client.post("/api/v1/product/", {"title": "New", "price": 100, "categories_id": [self.category.id]}, format="json").status_code, 201)
