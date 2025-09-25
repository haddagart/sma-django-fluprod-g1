from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import CustomerProfile, SellerProfile


@receiver(post_save, sender=User)
def create_profiles(sender, instance, created, **kwargs):
    """
    Crée automatiquement un profil client et vendeur après la création d'un User.
    Le username est modifié en username_buys (client) et username_sells (vendeur).
    """
    if created:
        # Création profil client
        customer_username = f"{instance.username}_buys"
        CustomerProfile.objects.create(user=instance, username_buys=customer_username)
        # On peut stocker ce "username client" dans un champ si besoin
        print(f"Profil client créé : {customer_username}")

        # Création profil vendeur (optionnel, pas forcément validé)
        seller_username = f"{instance.username}_sells"
        SellerProfile.objects.create(user=instance, username_sells=seller_username)
        print(f"Profil vendeur créé : {seller_username}")
