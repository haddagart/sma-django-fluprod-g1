from django.urls import path
from . import views

app_name = "catalog"

urlpatterns = [
    path("", views.product_list, name="product_list"),
    path("<int:product_id>/", views.product_detail, name="product_detail"),
    path(
        "category/<str:category_slug>/",
        views.product_by_category,
        name="product_by_category",
    ),
    path("search/", views.search_products, name="search_products"),
]
