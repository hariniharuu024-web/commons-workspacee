from decimal import Decimal

from django.conf import settings
from django.db import models


class MenuItem(models.Model):
    CATEGORIES = [
        ("beverages", "Beverages"),
        ("snacks", "Snacks"),
        ("meals", "Meals"),
        ("desserts", "Desserts"),
    ]

    name = models.CharField(max_length=80)
    category = models.CharField(max_length=15, choices=CATEGORIES, default="snacks")
    description = models.CharField(max_length=160, blank=True)
    price = models.DecimalField(max_digits=7, decimal_places=2)
    is_available = models.BooleanField(default=True)

    class Meta:
        ordering = ["category", "name"]

    def __str__(self):
        return self.name


class Order(models.Model):
    STATUS = [
        ("placed", "Placed"),
        ("preparing", "Preparing"),
        ("ready", "Ready"),
        ("delivered", "Delivered"),
        ("cancelled", "Cancelled"),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="cafe_orders")
    delivery_location = models.CharField(max_length=80, help_text="Desk number, cabin name or room")
    notes = models.CharField(max_length=160, blank=True)
    status = models.CharField(max_length=12, choices=STATUS, default="placed")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Order #{self.pk}"

    @property
    def total(self):
        return sum((item.line_total for item in self.items.all()), Decimal("0"))


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    menu_item = models.ForeignKey(MenuItem, on_delete=models.PROTECT, related_name="order_items")
    quantity = models.PositiveSmallIntegerField(default=1)
    unit_price = models.DecimalField(max_digits=7, decimal_places=2)

    def __str__(self):
        return f"{self.quantity} x {self.menu_item.name}"

    @property
    def line_total(self):
        return self.unit_price * self.quantity
