from django.db import models


class Author(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self) -> str:
        return self.name


class Article(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    authors = models.ManyToManyField(to=Author, related_name="articles")
    date_publication = models.DateField(auto_now_add=True)

    def __str__(self) -> str:
        return f"{self.title}"
