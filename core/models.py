from django.db import models
from django.utils import timezone
from ckeditor.fields import RichTextField
from taggit.managers import TaggableManager


class SiteSettings(models.Model):
    """Site-wide settings and configuration"""
    site_name = models.CharField(max_length=100, default="Excellence Academy")
    site_description = models.TextField(max_length=500, default="Empowering minds, building futures")
    logo = models.ImageField(upload_to='site/', blank=True, null=True)
    favicon = models.ImageField(upload_to='site/', blank=True, null=True)
    address = models.TextField(max_length=300, blank=True)
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    facebook_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True)
    instagram_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    announcement_banner = models.TextField(blank=True, help_text="Announcement to display at the top of all pages")
    announcement_active = models.BooleanField(default=False, help_text="Enable/disable the announcement banner")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Site Settings"
        verbose_name_plural = "Site Settings"

    def __str__(self):
        return f"Site Settings - {self.site_name}"


class HomePage(models.Model):
    """Homepage content and sections"""
    hero_title = models.CharField(max_length=200, default="Welcome to Excellence Academy")
    hero_subtitle = models.TextField(max_length=500, default="Empowering students to achieve their dreams")
    hero_image = models.ImageField(upload_to='homepage/', blank=True, null=True)
    about_title = models.CharField(max_length=200, default="About Our School")
    about_content = RichTextField(default="We are committed to providing quality education...")
    about_image = models.ImageField(upload_to='homepage/', blank=True, null=True)
    stats_students = models.IntegerField(default=500)
    stats_teachers = models.IntegerField(default=50)
    stats_years = models.IntegerField(default=25)
    stats_achievements = models.IntegerField(default=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Homepage"
        verbose_name_plural = "Homepage"

    def __str__(self):
        return "Homepage Content"


class Testimonial(models.Model):
    """Student and parent testimonials"""
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=100, blank=True)  # Student, Parent, Alumni
    content = models.TextField(max_length=500)
    image = models.ImageField(upload_to='testimonials/', blank=True, null=True)
    rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)], default=5)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.role}"


class Faculty(models.Model):
    """Faculty and staff information"""
    name = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    department = models.CharField(max_length=100, blank=True)
    bio = models.TextField(max_length=500, blank=True)
    image = models.ImageField(upload_to='faculty/', blank=True, null=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']
        verbose_name_plural = "Faculty"

    def __str__(self):
        return f"{self.name} - {self.position}"


class Achievement(models.Model):
    """School achievements and awards"""
    title = models.CharField(max_length=200)
    description = models.TextField(max_length=500)
    image = models.ImageField(upload_to='achievements/', blank=True, null=True)
    date_achieved = models.DateField()
    category = models.CharField(max_length=100, blank=True)  # Academic, Sports, Arts, etc.
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date_achieved']

    def __str__(self):
        return self.title 


class Announcement(models.Model):
    PRIORITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('urgent', 'Urgent'),
    ]
    
    title = models.CharField(max_length=200)
    content = models.TextField()
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='medium')
    is_active = models.BooleanField(default=True)
    show_on_homepage = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    expires_at = models.DateTimeField(blank=True, null=True, help_text="Leave blank for no expiration")
    
    class Meta:
        ordering = ['-priority', '-created_at']
    
    def __str__(self):
        return self.title
    
    def is_expired(self):
        if self.expires_at:
            from django.utils import timezone
            return timezone.now() > self.expires_at
        return False 