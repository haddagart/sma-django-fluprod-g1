from django.db import models
from django.conf import settings

User = settings.AUTH_USER_MODEL


class CustomerProfile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="customer_profile",
    )
    username_buys = models.CharField(
        max_length=150, unique=True
    )  # Assuming this is a unique identifier specific to the buying role.

    def __str__(self):
        return f"Profil client de {self.user.username}"


class SellerProfile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="seller_profile",
    )
    username_sells = models.CharField(
        max_length=150, unique=True
    )  # Assuming this is a unique identifier specific to the selling role.
    is_verified = models.BooleanField(default=False)

    def __str__(self):
        return f"Profil vendeur de {self.user.username}"
