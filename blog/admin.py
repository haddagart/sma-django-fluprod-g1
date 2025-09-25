from django.contrib import admin
from . import models

admin.site.site_title = "Administration du Blog"
admin.site.site_header = "Panneau d'administration du Blog"
admin.site.index_title = "Gestion des contenus"

# admin.site.register(models.Article)
# admin.site.register(models.Author)


@admin.register(models.Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ("title", "content", "date_publication", "est_recent")
    list_editable = ("content",)
    list_display_links = ("title",)
    list_filter = ("authors",)  # must be a table field
    search_fields = ("title", "content")

    def est_recent(self, obj):
        return obj.date_publication.year >= 2024

    est_recent.boolean = True  # type: ignore


@admin.register(models.Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ("name", "a_publier")
    list_display_links = ("name",)

    def a_publier(self, obj):
        return obj.articles.count() > 0

    a_publier.boolean = True  # type: ignore
