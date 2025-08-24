from django.shortcuts import render, get_object_or_404
from .models import Post, Category

def index(request):
    posts = Post.objects.all().order_by('-created_at')  # сортировка новые сверху
    return render(request, 'posts/index.html', {'posts': posts})

def post_detail(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    return render(request, 'posts/detail.html', {'post': post})

def category_posts(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    posts = Post.objects.filter(category=category).order_by('-created_at')
    return render(request, 'posts/category_posts.html', {'category': category, 'posts': posts})

def about(request):
    return render(request, 'posts/about.html')
