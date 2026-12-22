from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APITestCase
from product.models import Product
from .models import Order


class OrderAccessTests(APITestCase):
    def setUp(self):
        User = get_user_model()
        self.a = User.objects.create_user(username="alice", password="test-only-password")
        self.b = User.objects.create_user(username="bob", password="test-only-password")
        self.product = Product.objects.create(title="Test book", price=1000)
        self.inactive = Product.objects.create(title="Inactive", price=1000, active=False)
        self.other_order = Order.objects.create(user=self.b)
        self.other_order.product.add(self.product)
        self.url = "/api/v1/order/"

    def test_anonymous_cannot_read_or_create(self):
        self.assertIn(self.client.get(self.url).status_code, (401, 403))
        self.assertIn(self.client.post(self.url, {"product_ids": [self.product.id]}).status_code, (401, 403))

    def test_create_binds_owner_and_products(self):
        self.client.force_authenticate(self.a)
        response = self.client.post(self.url, {"user": self.b.id, "product_ids": [self.product.id]}, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED, response.data)
        order = Order.objects.get(pk=response.data["id"])
        self.assertEqual(order.user, self.a)
        self.assertEqual(list(order.product.all()), [self.product])

    def test_cannot_view_update_or_delete_another_users_order(self):
        self.client.force_authenticate(self.a)
        url = f"{self.url}{self.other_order.id}/"
        self.assertEqual(self.client.get(self.url).json(), [])
        self.assertEqual(self.client.get(url).status_code, 404)
        self.assertEqual(self.client.patch(url, {"product_ids": [self.product.id]}, format="json").status_code, 404)
        self.assertEqual(self.client.delete(url).status_code, 404)

    def test_reject_empty_and_inactive_products(self):
        self.client.force_authenticate(self.a)
        for product_ids in ([], [self.inactive.id]):
            self.assertEqual(self.client.post(self.url, {"product_ids": product_ids}, format="json").status_code, 400)
