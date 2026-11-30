from django.test import TestCase

from django.db.models.deletion import ProtectedError
from django.urls import reverse
from rest_framework.test import APITestCase

from .models import Category, Product


class ProductTests(TestCase):
    def test_category_with_products_cannot_be_deleted(self):
        category = Category.objects.create(name="Техніка")
        product = Product.objects.create(name="Навушники", price=1500, category=category)
        with self.assertRaises(ProtectedError):
            category.delete()
        self.assertTrue(Category.objects.filter(pk=category.pk).exists())
        self.assertEqual(Product.objects.get(pk=product.pk).category, category)


class ProductAPITests(APITestCase):
    def setUp(self):
        self.category = Category.objects.create(name='Техніка')
        self.url = reverse('products')

    def test_create_and_list_product(self):
        data = {'name': 'Миша', 'price': 950, 'category': self.category.pk}
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data, data)
        self.assertEqual(Product.objects.get().name, 'Миша')
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data, [data])

    def test_invalid_data_returns_errors_without_saving(self):
        cases = [
            {},
            {'name': '', 'price': 950, 'category': self.category.pk},
            {'name': 'Миша', 'price': -1, 'category': self.category.pk},
            {'name': 'Миша', 'price': 'invalid', 'category': self.category.pk},
            {'name': 'Миша', 'price': 950, 'category': self.category.pk + 100},
        ]
        for data in cases:
            with self.subTest(data=data):
                response = self.client.post(self.url, data, format='json')
                self.assertEqual(response.status_code, 400)
                self.assertFalse(Product.objects.exists())

    def test_allowed_methods(self):
        response = self.client.options(self.url)
        self.assertEqual(response['Allow'], 'GET, POST, HEAD, OPTIONS')
