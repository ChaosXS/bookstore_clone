from rest_framework import serializers
from .models import Order
from product.models import Product
from product.serializers import ProductSerializer


class OrderSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True, many=True)
    product_ids = serializers.PrimaryKeyRelatedField(
        queryset=Product.objects.filter(active=True),
        many=True,
        source="product",
        write_only=True,
        allow_empty=False,
    )

    class Meta:
        model = Order
        fields = ["id", "product", "product_ids", "user"]
        read_only_fields = ["user"]
