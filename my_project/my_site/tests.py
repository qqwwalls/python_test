from django.test import TestCase

from django.db.models.deletion import ProtectedError

from .models import Category, Product


class ProductTests(TestCase):
    def test_category_with_products_cannot_be_deleted(self):
        category = Category.objects.create(name="Техніка")
        product = Product.objects.create(name="Навушники", price=1500, category=category)
        with self.assertRaises(ProtectedError):
            category.delete()
        self.assertTrue(Category.objects.filter(pk=category.pk).exists())
        self.assertEqual(Product.objects.get(pk=product.pk).category, category)
