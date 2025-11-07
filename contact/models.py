from django.db import models
from django.utils import timezone


class Contact(models.Model):
    """Contact form submissions"""
    SUBJECT_CHOICES = [
        ('general', 'General Inquiry'),
        ('admission', 'Admission Inquiry'),
        ('academic', 'Academic Information'),
        ('events', 'Events Information'),
        ('technical', 'Technical Support'),
        ('other', 'Other'),
    ]
    
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    subject = models.CharField(max_length=20, choices=SUBJECT_CHOICES, default='general')
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    is_replied = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.subject}"


class Newsletter(models.Model):
    """Newsletter subscriptions"""
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=50, blank=True)
    last_name = models.CharField(max_length=50, blank=True)
    is_active = models.BooleanField(default=True)
    subscribed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-subscribed_at']

    def __str__(self):
        return self.email


class FAQ(models.Model):
    """Frequently Asked Questions"""
    CATEGORY_CHOICES = [
        ('admission', 'Admission'),
        ('academic', 'Academic'),
        ('student_life', 'Student Life'),
        ('facilities', 'Facilities'),
        ('fees', 'Fees & Financial Aid'),
        ('general', 'General'),
    ]
    
    question = models.CharField(max_length=500)
    answer = models.TextField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='general')
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['category', 'order', 'question']

    def __str__(self):
        return self.question


class ContactInfo(models.Model):
    """Contact information for different departments"""
    DEPARTMENT_CHOICES = [
        ('general', 'General Office'),
        ('admission', 'Admissions Office'),
        ('academic', 'Academic Affairs'),
        ('student_services', 'Student Services'),
        ('finance', 'Finance Office'),
        ('it_support', 'IT Support'),
        ('library', 'Library'),
        ('sports', 'Sports Department'),
        ('alumni', 'Alumni Relations'),
    ]
    
    department = models.CharField(max_length=20, choices=DEPARTMENT_CHOICES, unique=True)
    contact_person = models.CharField(max_length=100, blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    extension = models.CharField(max_length=10, blank=True)
    office_location = models.CharField(max_length=100, blank=True)
    office_hours = models.CharField(max_length=100, blank=True)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['department']

    def __str__(self):
        return self.get_department_display() 