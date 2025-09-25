from django.conf import settings
from django.db import models

# No longer need Product, ProductOption here directly as OrderItem links to StoreProductVariant
from stores.models import StoreProductVariant

User = settings.AUTH_USER_MODEL


class Order(models.Model):
    customer = models.ForeignKey(User, on_delete=models.CASCADE, related_name="orders")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_paid = models.BooleanField(default=False)
    status = models.CharField(
        max_length=20,
        choices=[
            ("pending", "En attente"),
            ("paid", "Payée"),
            ("shipped", "Expédiée"),
            ("cancelled", "Annulée"),
        ],
        default="pending",
    )
    shipping_address = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Commande #{self.id} de {self.customer.username}"

    def total_price(self):
        return sum(item.total_price() for item in self.items.all())


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    # Link directly to the specific product variant from the store that was ordered.
    # Set to null if the variant is deleted to preserve order history.
    store_product_variant = models.ForeignKey(
        StoreProductVariant,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,  # Added blank=True
        related_name="order_items",
        help_text="The specific product variant from a store that was ordered. Can be null if the variant is deleted.",
    )

    quantity = models.PositiveIntegerField(default=1)
    price_at_purchase = models.DecimalField(
        max_digits=10, decimal_places=2
    )  # Crucial for historical accuracy

    # Fields to capture product/option/store info at time of purchase,
    # in case StoreProductVariant or its linked objects are deleted.
    product_name_at_purchase = models.CharField(max_length=200, blank=True)
    option_value_at_purchase = models.CharField(max_length=100, blank=True)
    store_name_at_purchase = models.CharField(max_length=200, blank=True)

    def __str__(self):
        # Use captured names for resilience, fall back to variant if available
        if self.store_product_variant:
            return f"{self.store_product_variant.store_product.product.name} ({self.store_product_variant.option.value}) x {self.quantity} from {self.store_product_variant.store_product.store.name} (Order {self.order.id})"
        # Fallback if variant was deleted
        return f"{self.product_name_at_purchase} ({self.option_value_at_purchase}) x {self.quantity} from {self.store_name_at_purchase} (Order {self.order.id})"

    def total_price(self):
        return self.price_at_purchase * self.quantity

    def save(self, *args, **kwargs):
        # Populate historical data fields if this is a new OrderItem and a variant is linked
        if (
            self.store_product_variant and not self.pk
        ):  # self.pk is None for new objects
            self.price_at_purchase = self.store_product_variant.final_price()
            self.product_name_at_purchase = (
                self.store_product_variant.store_product.product.name
            )
            self.option_value_at_purchase = self.store_product_variant.option.value
            self.store_name_at_purchase = (
                self.store_product_variant.store_product.store.name
            )
        super().save(*args, **kwargs)
