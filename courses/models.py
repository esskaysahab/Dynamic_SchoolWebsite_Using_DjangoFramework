from django.db import models
from django.urls import reverse
from ckeditor.fields import RichTextField


class Department(models.Model):
    """Academic departments"""
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    head_of_department = models.CharField(max_length=100, blank=True)
    contact_email = models.EmailField(blank=True)
    contact_phone = models.CharField(max_length=20, blank=True)
    image = models.ImageField(upload_to='departments/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('courses:department_detail', kwargs={'slug': self.slug})


class Program(models.Model):
    """Academic programs/degrees"""
    LEVEL_CHOICES = [
        ('undergraduate', 'Undergraduate'),
        ('graduate', 'Graduate'),
        ('postgraduate', 'Postgraduate'),
        ('diploma', 'Diploma'),
        ('certificate', 'Certificate'),
    ]
    
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='programs')
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES, default='undergraduate')
    duration = models.CharField(max_length=50, blank=True)  # e.g., "4 years", "2 semesters"
    description = RichTextField()
    objectives = RichTextField(blank=True)
    requirements = RichTextField(blank=True)
    career_prospects = RichTextField(blank=True)
    image = models.ImageField(upload_to='programs/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['department', 'name']

    def __str__(self):
        return f"{self.name} - {self.department.name}"

    def get_absolute_url(self):
        return reverse('courses:program_detail', kwargs={'slug': self.slug})


class Course(models.Model):
    """Individual courses"""
    CREDIT_CHOICES = [
        (1, '1 Credit'),
        (2, '2 Credits'),
        (3, '3 Credits'),
        (4, '4 Credits'),
        (5, '5 Credits'),
        (6, '6 Credits'),
    ]
    
    SEMESTER_CHOICES = [
        (1, 'First Semester'),
        (2, 'Second Semester'),
        (3, 'Third Semester'),
        (4, 'Fourth Semester'),
        (5, 'Fifth Semester'),
        (6, 'Sixth Semester'),
        (7, 'Seventh Semester'),
        (8, 'Eighth Semester'),
    ]
    
    code = models.CharField(max_length=20, unique=True)
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    program = models.ForeignKey(Program, on_delete=models.CASCADE, related_name='courses')
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='courses')
    description = RichTextField()
    objectives = RichTextField(blank=True)
    prerequisites = models.TextField(blank=True)
    credits = models.IntegerField(choices=CREDIT_CHOICES, default=3)
    semester = models.IntegerField(choices=SEMESTER_CHOICES, default=1)
    hours_per_week = models.CharField(max_length=20, blank=True)  # e.g., "3 hours lecture, 2 hours lab"
    syllabus = RichTextField(blank=True)
    textbooks = RichTextField(blank=True)
    is_core = models.BooleanField(default=False)
    is_elective = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['program', 'semester', 'code']

    def __str__(self):
        return f"{self.code} - {self.title}"

    def get_absolute_url(self):
        return reverse('courses:course_detail', kwargs={'slug': self.slug})


class FacultyCourse(models.Model):
    """Faculty assigned to courses"""
    faculty_name = models.CharField(max_length=100)
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='faculty')
    email = models.EmailField(blank=True)
    office_hours = models.CharField(max_length=100, blank=True)
    office_location = models.CharField(max_length=100, blank=True)
    bio = models.TextField(blank=True)
    image = models.ImageField(upload_to='faculty_courses/', blank=True, null=True)
    is_primary = models.BooleanField(default=False)  # Primary instructor
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['course', '-is_primary', 'faculty_name']

    def __str__(self):
        return f"{self.faculty_name} - {self.course.title}"


class CourseSchedule(models.Model):
    """Course schedules and timetables"""
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='schedules')
    day_of_week = models.CharField(max_length=20, choices=[
        ('monday', 'Monday'),
        ('tuesday', 'Tuesday'),
        ('wednesday', 'Wednesday'),
        ('thursday', 'Thursday'),
        ('friday', 'Friday'),
        ('saturday', 'Saturday'),
        ('sunday', 'Sunday'),
    ])
    start_time = models.TimeField()
    end_time = models.TimeField()
    room = models.CharField(max_length=50, blank=True)
    building = models.CharField(max_length=50, blank=True)
    class_type = models.CharField(max_length=20, choices=[
        ('lecture', 'Lecture'),
        ('lab', 'Laboratory'),
        ('tutorial', 'Tutorial'),
        ('seminar', 'Seminar'),
    ], default='lecture')
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['course', 'day_of_week', 'start_time']

    def __str__(self):
        return f"{self.course.title} - {self.get_day_of_week_display()} {self.start_time}-{self.end_time}" 