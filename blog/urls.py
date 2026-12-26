from django.urls import path

from . import views

app_name = 'blog'
urlpatterns = [
    path('', views.ArticleListView.as_view(), name='index'),
    path('new/', views.ArticleCreateView.as_view(), name='article-create'),
    path('<int:pk>/', views.ArticleDetailView.as_view(), name='article-detail'),
    path('update/<int:pk>/', views.ArticleUpdateView.as_view(), name='article-update'),
    path('delete/<int:pk>/', views.ArticleDeleteView.as_view(), name='article-delete'),
    path('category/new/', views.CategoryCreateView.as_view(), name='category-create'),
    path('tag/new/', views.TagCreateView.as_view(), name='tag-create'),
    path('api/articles/', views.ArticleListAPI.as_view(), name='article-list-api'),
    path('api/articles/<int:pk>/', views.ArticleDetailAPI.as_view(), name='article-detail-api'),
]
