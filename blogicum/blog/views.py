from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from .models import Category, Post

POSTS_PER_PAGE = 5


def get_post_queryset():
    """Возвращает QuerySet с опубликованными публикациями."""
    return Post.objects.filter(
        is_published=True,
        category__is_published=True,
        pub_date__lte=timezone.now()
    ).select_related('category', 'author', 'location')


def index(request):
    """Отображает главную страницу с последними публикациями."""
    post_list = get_post_queryset()[:POSTS_PER_PAGE]
    context = {
        'post_list': post_list,
    }
    return render(request, 'blog/index.html', context)


def post_detail(request, post_id):
    """Страница с подробной информацией о публикации."""
    post = get_object_or_404(get_post_queryset(),
                             id=post_id)
    context = {
        'post': post,
    }
    return render(request, 'blog/detail.html', context)


def category_posts(request, category_slug):
    """Страница со списком публикаций в категории."""
    category = get_object_or_404(Category,
                                 slug=category_slug,
                                 is_published=True)
    post_list = get_post_queryset().filter(
        category=category
    )
    context = {
        'post_list': post_list,
        'category': category,
    }
    return render(request, 'blog/category.html', context)
