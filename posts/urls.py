from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),  # главная страница
    path('post/<int:post_id>/', views.post_detail, name='post_detail'),  # детали поста
    path('category/<int:category_id>/', views.category_posts, name='category_posts'),  # посты категории
    path('about/', views.about, name='about'),  # страница о нас
]
