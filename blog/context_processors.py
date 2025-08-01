from .models import Category, Tag

def blog_context(request):
    """Add blog-related context to all templates"""
    return {
        'categories': Category.objects.all().order_by('name'),
        'recent_posts': Post.objects.filter(status='published')[:5],
    }