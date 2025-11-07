from django.contrib import admin
from .models import (
    SiteSettings, HomePage, Faculty, Achievement, 
    Testimonial, Announcement
)


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = ['site_name', 'email', 'announcement_active']
    fieldsets = (
        ('Basic Information', {
            'fields': ('site_name', 'site_description', 'logo', 'favicon')
        }),
        ('Contact Information', {
            'fields': ('address', 'phone', 'email')
        }),
        ('Social Media', {
            'fields': ('facebook_url', 'twitter_url', 'instagram_url', 'linkedin_url')
        }),
        ('Announcements', {
            'fields': ('announcement_banner', 'announcement_active'),
            'description': 'Configure site-wide announcements'
        }),
    )


@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ['title', 'priority', 'is_active', 'show_on_homepage', 'created_at', 'expires_at']
    list_filter = ['priority', 'is_active', 'show_on_homepage', 'created_at']
    list_editable = ['is_active', 'show_on_homepage']
    search_fields = ['title', 'content']
    date_hierarchy = 'created_at'
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'content')
        }),
        ('Display Settings', {
            'fields': ('priority', 'is_active', 'show_on_homepage')
        }),
        ('Timing', {
            'fields': ('expires_at',),
            'description': 'Set expiration date to automatically hide the announcement'
        }),
    )


@admin.register(HomePage)
class HomePageAdmin(admin.ModelAdmin):
    list_display = ['hero_title', 'updated_at']
    fieldsets = (
        ('Hero Section', {
            'fields': ('hero_title', 'hero_subtitle', 'hero_image')
        }),
        ('About Section', {
            'fields': ('about_title', 'about_content', 'about_image')
        }),
        ('Statistics', {
            'fields': ('stats_students', 'stats_teachers', 'stats_years', 'stats_achievements')
        }),
    )


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ['name', 'role', 'rating', 'is_active', 'created_at']
    list_filter = ['is_active', 'rating', 'role']
    list_editable = ['is_active', 'rating']
    search_fields = ['name', 'content']


@admin.register(Faculty)
class FacultyAdmin(admin.ModelAdmin):
    list_display = ['name', 'position', 'department', 'is_active', 'created_at']
    list_filter = ['is_active', 'department']
    list_editable = ['is_active']
    search_fields = ['name', 'position', 'department']
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'position', 'department', 'image')
        }),
        ('Contact Information', {
            'fields': ('email', 'phone')
        }),
        ('Additional Information', {
            'fields': ('bio', 'is_active')
        }),
    )


@admin.register(Achievement)
class AchievementAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'date_achieved', 'is_featured', 'created_at']
    list_filter = ['category', 'is_featured', 'date_achieved']
    list_editable = ['is_featured']
    search_fields = ['title', 'description', 'category']
    date_hierarchy = 'date_achieved' 