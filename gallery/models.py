from django.db import models
from django.utils import timezone
from django.urls import reverse


class Album(models.Model):
    """Photo albums"""
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    cover_image = models.ImageField(upload_to='albums/', blank=True, null=True)
    event_date = models.DateField(blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    is_public = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('gallery:album_detail', kwargs={'slug': self.slug})

    def get_photo_count(self):
        return self.photos.count()


class Photo(models.Model):
    """Individual photos"""
    title = models.CharField(max_length=200, blank=True)
    album = models.ForeignKey(Album, on_delete=models.CASCADE, related_name='photos')
    image = models.ImageField(upload_to='photos/')
    caption = models.TextField(blank=True)
    photographer = models.CharField(max_length=100, blank=True)
    taken_date = models.DateField(blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['album', 'order', 'created_at']

    def __str__(self):
        return self.title or f"Photo {self.id}"

    def get_absolute_url(self):
        return reverse('gallery:photo_detail', kwargs={'pk': self.pk})


class Video(models.Model):
    """Video content"""
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    video_url = models.URLField(help_text="YouTube or Vimeo URL")
    thumbnail = models.ImageField(upload_to='videos/', blank=True, null=True)
    duration = models.CharField(max_length=20, blank=True)  # e.g., "5:30"
    category = models.CharField(max_length=100, blank=True)
    is_featured = models.BooleanField(default=False)
    is_public = models.BooleanField(default=True)
    views = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('gallery:video_detail', kwargs={'slug': self.slug})

    def increment_views(self):
        self.views += 1
        self.save(update_fields=['views'])


class Document(models.Model):
    """Documents and files"""
    DOCUMENT_TYPES = [
        ('brochure', 'Brochure'),
        ('handbook', 'Handbook'),
        ('newsletter', 'Newsletter'),
        ('form', 'Form'),
        ('policy', 'Policy'),
        ('other', 'Other'),
    ]
    
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    file = models.FileField(upload_to='documents/')
    document_type = models.CharField(max_length=20, choices=DOCUMENT_TYPES, default='other')
    file_size = models.CharField(max_length=20, blank=True)
    downloads = models.PositiveIntegerField(default=0)
    is_public = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('gallery:document_detail', kwargs={'slug': self.slug})

    def increment_downloads(self):
        self.downloads += 1
        self.save(update_fields=['downloads']) 