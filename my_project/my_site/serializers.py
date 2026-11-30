from rest_framework import serializers

from .models import Product


class ProductSerializer(serializers.ModelSerializer):
    price = serializers.IntegerField(min_value=0)

    class Meta:
        model = Product
        fields = ['name', 'price', 'category']
