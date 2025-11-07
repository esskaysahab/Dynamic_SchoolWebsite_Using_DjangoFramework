from django.contrib import admin
from .models import Album, Photo, Video, Document


@admin.register(Album)
class AlbumAdmin(admin.ModelAdmin):
    list_display = ['title', 'event_date', 'is_featured', 'is_public', 'created_at']
    list_filter = ['is_featured', 'is_public', 'event_date', 'created_at']
    list_editable = ['is_featured', 'is_public']
    search_fields = ['title', 'description']
    prepopulated_fields = {'slug': ('title',)}
    date_hierarchy = 'created_at'


@admin.register(Photo)
class PhotoAdmin(admin.ModelAdmin):
    list_display = ['title', 'album', 'photographer', 'is_featured', 'order', 'created_at']
    list_filter = ['is_featured', 'album', 'created_at']
    list_editable = ['is_featured', 'order']
    search_fields = ['title', 'caption', 'photographer', 'album__title']
    date_hierarchy = 'created_at'
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'album', 'image')
        }),
        ('Details', {
            'fields': ('caption', 'photographer', 'taken_date')
        }),
        ('Settings', {
            'fields': ('is_featured', 'order')
        }),
    )


@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'duration', 'is_featured', 'is_public', 'views', 'created_at']
    list_filter = ['is_featured', 'is_public', 'category', 'created_at']
    list_editable = ['is_featured', 'is_public']
    search_fields = ['title', 'description', 'category']
    prepopulated_fields = {'slug': ('title',)}
    date_hierarchy = 'created_at'
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'video_url', 'thumbnail')
        }),
        ('Details', {
            'fields': ('description', 'duration', 'category')
        }),
        ('Settings', {
            'fields': ('is_featured', 'is_public')
        }),
    )


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ['title', 'document_type', 'file_size', 'downloads', 'is_public', 'created_at']
    list_filter = ['document_type', 'is_public', 'created_at']
    list_editable = ['is_public']
    search_fields = ['title', 'description']
    prepopulated_fields = {'slug': ('title',)}
    date_hierarchy = 'created_at'
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'file', 'document_type')
        }),
        ('Details', {
            'fields': ('description', 'file_size')
        }),
        ('Settings', {
            'fields': ('is_public',)
        }),
    ) 