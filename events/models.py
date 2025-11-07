from django.db import models
from django.utils import timezone
from django.urls import reverse
from ckeditor.fields import RichTextField


class EventCategory(models.Model):
    """Event categories"""
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    color = models.CharField(max_length=7, default="#007bff")  # Hex color code
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Event Categories"
        ordering = ['name']

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('events:category_detail', kwargs={'slug': self.slug})


class Event(models.Model):
    """School events and activities"""
    STATUS_CHOICES = [
        ('upcoming', 'Upcoming'),
        ('ongoing', 'Ongoing'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = RichTextField()
    category = models.ForeignKey(EventCategory, on_delete=models.CASCADE, related_name='events')
    start_date = models.DateTimeField()
    end_date = models.DateTimeField()
    location = models.CharField(max_length=200, blank=True)
    organizer = models.CharField(max_length=100, blank=True)
    contact_email = models.EmailField(blank=True)
    contact_phone = models.CharField(max_length=20, blank=True)
    image = models.ImageField(upload_to='events/', blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    is_public = models.BooleanField(default=True)
    max_participants = models.PositiveIntegerField(blank=True, null=True)
    current_participants = models.PositiveIntegerField(default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='upcoming')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['start_date']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('events:event_detail', kwargs={'slug': self.slug})

    def is_registration_open(self):
        """Check if event registration is still open"""
        now = timezone.now()
        return (
            self.status == 'upcoming' and 
            now < self.start_date and
            (not self.max_participants or self.current_participants < self.max_participants)
        )

    def get_status_display(self):
        """Get human-readable status"""
        now = timezone.now()
        if self.status == 'cancelled':
            return 'Cancelled'
        elif now < self.start_date:
            return 'Upcoming'
        elif self.start_date <= now <= self.end_date:
            return 'Ongoing'
        else:
            return 'Completed'


class EventRegistration(models.Model):
    """Event registration for participants"""
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='registrations')
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    organization = models.CharField(max_length=100, blank=True)
    dietary_restrictions = models.TextField(blank=True)
    special_requirements = models.TextField(blank=True)
    registration_date = models.DateTimeField(auto_now_add=True)
    is_confirmed = models.BooleanField(default=False)
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ['-registration_date']
        unique_together = ['event', 'email']

    def __str__(self):
        return f"{self.name} - {self.event.title}"


class Calendar(models.Model):
    """Academic calendar and important dates"""
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    start_date = models.DateField()
    end_date = models.DateField()
    event_type = models.CharField(max_length=50, blank=True)  # Holiday, Exam, etc.
    is_important = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['start_date']

    def __str__(self):
        return self.title 