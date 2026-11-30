from django.contrib import admin
from .models import Article

admin.site.site_header = "Smart News Admin"
admin.site.site_title = "Smart News Admin"
admin.site.index_title = "Manage your newsroom"


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ("title", "source", "sentiment", "published_at")
    list_filter = ("sentiment", "source")
    search_fields = ("title", "description")
    date_hierarchy = "published_at"
    ordering = ("-published_at",)
    list_per_page = 25
