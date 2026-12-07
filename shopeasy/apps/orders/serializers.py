from django.db import transaction  # pyright: ignore[reportMissingModuleSource]
from rest_framework import serializers  # pyright: ignore[reportMissingImports]
from apps.products.models import Product
from .models import Order, OrderItem


class OrderItemSerializer(serializers.ModelSerializer):
    product_name = serializers.ReadOnlyField(source="product.name")

    class Meta:
        model = OrderItem
        fields = ("id", "product", "product_name", "quantity", "price")
        read_only_fields = ("price",)


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True)

    class Meta:
        model = Order
        fields = ("id", "status", "shipping_address", "total_amount", "created_at", "items")
        read_only_fields = ("status", "total_amount", "created_at")

    @transaction.atomic
    def create(self, validated_data):
        items_data = validated_data.pop("items")
        user = self.context["request"].user
        order = Order.objects.create(user=user, **validated_data)

        total = 0
        for item in items_data:
            product = Product.objects.select_for_update().get(pk=item["product"].id)
            qty = item["quantity"]

            if product.stock < qty:
                raise serializers.ValidationError(
                    f"Insufficient stock for '{product.name}'. Available: {product.stock}"
                )

            product.stock -= qty
            product.save()

            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=qty,
                price=product.price,
            )
            total += product.price * qty

        order.total_amount = total
        order.save()
        return order