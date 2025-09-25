from django.urls import path
from . import views

app_name = "blog"

urlpatterns = [
    path("", views.index, name="blog_index"),
    path("article/<int:id>", views.read, name="blog_read_article"),
]
