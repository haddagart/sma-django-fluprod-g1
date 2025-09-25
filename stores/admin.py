from django.contrib import admin
from . import models

admin.site.register(models.Store)
admin.site.register(models.StoreProduct)
admin.site.register(models.StoreProductImage)
admin.site.register(models.StoreProductVariant)
