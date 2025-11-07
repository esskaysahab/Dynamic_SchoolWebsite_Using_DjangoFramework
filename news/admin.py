from django.contrib import admin
from .models import Category, Article, Announcement


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'created_at']
    list_editable = ['slug']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'category', 'status', 'is_featured', 'views', 'published_at']
    list_filter = ['status', 'is_featured', 'category', 'published_at']
    list_editable = ['status', 'is_featured']
    search_fields = ['title', 'content', 'author']
    prepopulated_fields = {'slug': ('title',)}
    date_hierarchy = 'published_at'
    fieldsets = (
        ('Content', {
            'fields': ('title', 'slug', 'content', 'excerpt', 'featured_image')
        }),
        ('Metadata', {
            'fields': ('author', 'category', 'tags', 'status')
        }),
        ('Display Options', {
            'fields': ('is_featured', 'published_at')
        }),
    )


@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ['title', 'priority', 'is_active', 'start_date', 'end_date', 'created_at']
    list_filter = ['priority', 'is_active', 'start_date', 'end_date']
    list_editable = ['priority', 'is_active']
    search_fields = ['title', 'content']
    date_hierarchy = 'created_at'
    fieldsets = (
        ('Content', {
            'fields': ('title', 'content')
        }),
        ('Settings', {
            'fields': ('priority', 'is_active', 'start_date', 'end_date')
        }),
    ) 