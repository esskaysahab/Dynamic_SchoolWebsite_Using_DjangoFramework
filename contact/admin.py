from django.contrib import admin
from .models import Contact, Newsletter, FAQ, ContactInfo


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'is_read', 'is_replied', 'created_at']
    list_filter = ['subject', 'is_read', 'is_replied', 'created_at']
    list_editable = ['is_read', 'is_replied']
    search_fields = ['name', 'email', 'message']
    date_hierarchy = 'created_at'
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Contact Information', {
            'fields': ('name', 'email', 'phone', 'subject')
        }),
        ('Message', {
            'fields': ('message',)
        }),
        ('Status', {
            'fields': ('is_read', 'is_replied')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Newsletter)
class NewsletterAdmin(admin.ModelAdmin):
    list_display = ['email', 'first_name', 'last_name', 'is_active', 'subscribed_at']
    list_filter = ['is_active', 'subscribed_at']
    list_editable = ['is_active']
    search_fields = ['email', 'first_name', 'last_name']
    date_hierarchy = 'subscribed_at'


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ['question', 'category', 'order', 'is_active', 'created_at']
    list_filter = ['category', 'is_active', 'created_at']
    list_editable = ['order', 'is_active']
    search_fields = ['question', 'answer']
    fieldsets = (
        ('Content', {
            'fields': ('question', 'answer')
        }),
        ('Organization', {
            'fields': ('category', 'order', 'is_active')
        }),
    )


@admin.register(ContactInfo)
class ContactInfoAdmin(admin.ModelAdmin):
    list_display = ['department', 'contact_person', 'email', 'phone', 'is_active']
    list_filter = ['department', 'is_active']
    list_editable = ['is_active']
    search_fields = ['contact_person', 'email', 'phone']
    fieldsets = (
        ('Department Information', {
            'fields': ('department', 'contact_person', 'description')
        }),
        ('Contact Details', {
            'fields': ('email', 'phone', 'extension')
        }),
        ('Location', {
            'fields': ('office_location', 'office_hours')
        }),
        ('Settings', {
            'fields': ('is_active',)
        }),
    ) 