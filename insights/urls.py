from django.urls import path
from . import views

urlpatterns = [
    path('article/<int:pk>/analyze/', views.analyze_article, name='analyze_article'),
    path('article/<int:pk>/summary/', views.generate_summary_view, name='generate_summary'),
    path('dashboard/', views.dashboard, name='dashboard'),
]