from django.urls import path
from . import views

urlpatterns = [
    path("", views.article_list, name="article_list"),
    path("article/<int:pk>/", views.article_detail, name="article_detail"),
    path("api/status/", views.api_status, name="api_status"),
    path("api/refresh/", views.refresh_news, name="refresh_news"),

   
]