from django.db import models
from django.conf import settings
from stores.models import StoreProductVariant  # Import the specific variant from stores

User = settings.AUTH_USER_MODEL


class Cart(models.Model):
    customer = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="carts", null=True, blank=True
    )
    session_key = models.CharField(max_length=40, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        if self.customer:
            return f"Panier de {self.customer.username}"
        return f"Panier (session {self.session_key})"

    def total_price(self):
        return sum(item.total_price() for item in self.items.all())


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name="items")
    # Link directly to the store's specific product variant
    store_product_variant = models.ForeignKey(
        StoreProductVariant, on_delete=models.CASCADE, related_name="cart_items"
    )
    quantity = models.PositiveIntegerField(default=1)

    class Meta:
        # A specific product variant can only appear once in a given cart
        unique_together = ("cart", "store_product_variant")

    def __str__(self):
        return f"{self.store_product_variant.store_product.product.name} ({self.store_product_variant.option.value}) x {self.quantity} from {self.store_product_variant.store_product.store.name}"

    def unit_price(self):
        # The price is determined by the StoreProductVariant's final_price method
        return self.store_product_variant.final_price()

    def total_price(self):
        return self.unit_price() * self.quantity
