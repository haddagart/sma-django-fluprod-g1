from django.conf import settings
from django.db import models
from catalog.models import (
    Product,
    ProductOption,
)  # Assumed existing from catalog/models.py

User = settings.AUTH_USER_MODEL


class Store(models.Model):
    seller = models.ForeignKey(User, on_delete=models.CASCADE, related_name="stores")
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} (vendeur: {self.seller.username})"


class StoreProduct(models.Model):
    """
    Un produit global du catalogue exposé dans un magasin donné.
    """

    store = models.ForeignKey(Store, on_delete=models.CASCADE, related_name="products")
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name="store_entries"
    )
    custom_description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = (
            "store",
            "product",
        )  # A store should only expose a global product once

    def __str__(self):
        return f"{self.product.name} chez {self.store.name}"


class StoreProductVariant(models.Model):
    """
    Variante d’un produit (option précise) proposée dans un magasin.
    Permet de gérer stock, prix spécifique et images personnalisées.
    """

    store_product = models.ForeignKey(
        StoreProduct, on_delete=models.CASCADE, related_name="variants"
    )
    option = models.ForeignKey(
        ProductOption, on_delete=models.CASCADE, related_name="store_variants"
    )
    price_override = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        help_text="Si défini, remplace le prix calculé (base + extra).",
    )
    stock = models.PositiveIntegerField(default=0)

    class Meta:
        # A specific product option can only be offered once per StoreProduct
        unique_together = ("store_product", "option")

    def __str__(self):
        return f"{self.store_product.store.name} - {self.store_product.product.name} ({self.option.value})"

    def final_price(self):
        if self.price_override is not None:
            return self.price_override
        # Ensure Product has a base_price and ProductOption has an extra_price (as in the assumed catalog/models.py)
        return self.store_product.product.base_price + self.option.extra_price


class StoreProductImage(models.Model):
    """
    Images personnalisées d’un produit dans un magasin (différentes du catalogue global).
    """

    store_product = models.ForeignKey(
        StoreProduct, on_delete=models.CASCADE, related_name="images"
    )
    image = models.ImageField(upload_to="store_products/")

    def __str__(self):
        return (
            f"Image {self.store_product.product.name} ({self.store_product.store.name})"
        )
