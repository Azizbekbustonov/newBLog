from django.urls import path
from .views import (
    ArticleListView,
    ArticleDetailView,
    ArticleUpdateView,
    ArticleDeleteView,
    ArticleCreateView
)
from .views import buy_ticket

urlpatterns = [
    path('<int:pk>/buy_ticket/', buy_ticket, name='buy_ticket'),
    path('', ArticleListView.as_view(), name='home'),
    path('', ArticleListView.as_view(), name='article_list'),
path('yonalishlar/', ArticleListView.as_view(template_name='yonalishlar.html'), name='yonalishlar'),
    path('<int:pk>/', ArticleDetailView.as_view(), name='article_detail'),
    path('<int:pk>/edit/', ArticleUpdateView.as_view(), name='article_edit'),
    path('<int:pk>/delete/', ArticleDeleteView.as_view(), name='article_delete'),
    path('create/', ArticleCreateView.as_view(), name='article_create'),
]