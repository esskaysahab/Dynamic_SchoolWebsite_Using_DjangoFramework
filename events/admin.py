from django.contrib import admin
from .models import EventCategory, Event, EventRegistration, Calendar


@admin.register(EventCategory)
class EventCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'color', 'created_at']
    list_editable = ['color']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'start_date', 'end_date', 'is_featured', 'status', 'current_participants']
    list_filter = ['category', 'is_featured', 'status', 'start_date', 'end_date']
    list_editable = ['is_featured', 'status']
    search_fields = ['title', 'description', 'location', 'organizer']
    prepopulated_fields = {'slug': ('title',)}
    date_hierarchy = 'start_date'
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'description', 'category', 'image')
        }),
        ('Date and Time', {
            'fields': ('start_date', 'end_date')
        }),
        ('Location and Contact', {
            'fields': ('location', 'organizer', 'contact_email', 'contact_phone')
        }),
        ('Settings', {
            'fields': ('is_featured', 'is_public', 'status')
        }),
        ('Registration', {
            'fields': ('max_participants', 'current_participants')
        }),
    )


@admin.register(EventRegistration)
class EventRegistrationAdmin(admin.ModelAdmin):
    list_display = ['name', 'event', 'email', 'registration_date', 'is_confirmed']
    list_filter = ['is_confirmed', 'registration_date', 'event']
    list_editable = ['is_confirmed']
    search_fields = ['name', 'email', 'event__title']
    date_hierarchy = 'registration_date'
    fieldsets = (
        ('Registration Details', {
            'fields': ('event', 'name', 'email', 'phone', 'organization')
        }),
        ('Special Requirements', {
            'fields': ('dietary_restrictions', 'special_requirements')
        }),
        ('Admin', {
            'fields': ('is_confirmed', 'notes')
        }),
    )


@admin.register(Calendar)
class CalendarAdmin(admin.ModelAdmin):
    list_display = ['title', 'event_type', 'start_date', 'end_date', 'is_important', 'created_at']
    list_filter = ['event_type', 'is_important', 'start_date', 'end_date']
    list_editable = ['is_important']
    search_fields = ['title', 'description', 'event_type']
    date_hierarchy = 'start_date' 