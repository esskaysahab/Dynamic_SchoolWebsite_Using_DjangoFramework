from .models import Announcement, SiteSettings
from django.utils import timezone


def announcements_processor(request):
    """Make announcements available on all pages"""
    active_announcements = Announcement.objects.filter(
        is_active=True
    ).exclude(
        expires_at__lt=timezone.now()
    ).order_by('-priority', '-created_at')[:3]
    
    try:
        site_settings = SiteSettings.objects.first()
    except SiteSettings.DoesNotExist:
        site_settings = None
    
    return {
        'announcements': active_announcements,
        'site_settings': site_settings,
    } 