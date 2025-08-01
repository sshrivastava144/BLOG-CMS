from django import template
from ..models import Post, Category

register = template.Library()

@register.simple_tag
def get_recent_posts(count=5):
    return Post.objects.filter(status='published').select_related('author', 'category')[:count]

@register.simple_tag
def get_categories_with_counts():
    categories = Category.objects.all().prefetch_related('posts')
    return [(cat, cat.posts.filter(status='published').count()) for cat in categories]

@register.inclusion_tag('blog/tags/categories_widget.html')
def show_categories():
    categories = Category.objects.all().prefetch_related('posts')
    return {'categories': categories}