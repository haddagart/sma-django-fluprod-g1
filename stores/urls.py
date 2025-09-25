from django.urls import path
from . import views

urlpatterns = [
    path('', views.store_list, name='store_list'),
    # path('<int:store_id>/', views.store_detail, name='store_detail'),
    # path('create/', views.store_create, name='store_create'),
    # path('delete', views.store_delete, name="store_delete"),
    # path('update', views.store_update, name="store_update"),
]