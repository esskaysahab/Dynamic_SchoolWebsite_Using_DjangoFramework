from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView
from django.db.models import Q
from django.core.paginator import Paginator
from .models import Article, Category, Announcement


class ArticleListView(ListView):
    """List all published articles"""
    model = Article
    template_name = 'news/article_list.html'
    context_object_name = 'articles'
    paginate_by = 10

    def get_queryset(self):
        return Article.objects.filter(status='published').select_related('category')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        context['featured_articles'] = Article.objects.filter(
            status='published', is_featured=True
        )[:3]
        context['announcements'] = Announcement.objects.filter(is_active=True)[:5]
        return context


class ArticleDetailView(DetailView):
    """Individual article detail view"""
    model = Article
    template_name = 'news/article_detail.html'
    context_object_name = 'article'

    def get_queryset(self):
        return Article.objects.filter(status='published')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        article = self.get_object()
        article.increment_views()
        
        # Related articles
        context['related_articles'] = Article.objects.filter(
            status='published',
            category=article.category
        ).exclude(id=article.id)[:3]
        
        # Recent articles
        context['recent_articles'] = Article.objects.filter(
            status='published'
        ).exclude(id=article.id)[:5]
        
        return context


class CategoryDetailView(ListView):
    """Articles filtered by category"""
    model = Article
    template_name = 'news/category_detail.html'
    context_object_name = 'articles'
    paginate_by = 10

    def get_queryset(self):
        self.category = get_object_or_404(Category, slug=self.kwargs['slug'])
        return Article.objects.filter(
            status='published',
            category=self.category
        ).select_related('category')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['category'] = self.category
        context['categories'] = Category.objects.all()
        return context


def search_articles(request):
    """Search articles by title, content, or tags"""
    query = request.GET.get('q', '')
    articles = []
    
    if query:
        articles = Article.objects.filter(
            Q(title__icontains=query) |
            Q(content__icontains=query) |
            Q(excerpt__icontains=query) |
            Q(tags__name__icontains=query),
            status='published'
        ).distinct().select_related('category')
    
    # Pagination
    paginator = Paginator(articles, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'articles': page_obj,
        'query': query,
        'categories': Category.objects.all(),
    }
    return render(request, 'news/search_results.html', context)


def announcements(request):
    """List all current announcements"""
    announcements = Announcement.objects.filter(is_active=True).order_by('-priority', '-created_at')
    
    context = {
        'announcements': announcements,
    }
    return render(request, 'news/announcements.html', context) 