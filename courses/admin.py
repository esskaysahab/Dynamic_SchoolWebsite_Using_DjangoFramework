from django.contrib import admin
from .models import Department, Program, Course, FacultyCourse, CourseSchedule


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ['name', 'head_of_department', 'contact_email', 'created_at']
    list_editable = ['head_of_department', 'contact_email']
    search_fields = ['name', 'description', 'head_of_department']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Program)
class ProgramAdmin(admin.ModelAdmin):
    list_display = ['name', 'department', 'level', 'duration', 'is_active', 'created_at']
    list_filter = ['level', 'is_active', 'department', 'created_at']
    list_editable = ['is_active']
    search_fields = ['name', 'description', 'department__name']
    prepopulated_fields = {'slug': ('name',)}
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'department', 'level', 'duration', 'image')
        }),
        ('Content', {
            'fields': ('description', 'objectives', 'requirements', 'career_prospects')
        }),
        ('Settings', {
            'fields': ('is_active',)
        }),
    )


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['code', 'title', 'program', 'department', 'credits', 'semester', 'is_active', 'is_core', 'is_elective']
    list_filter = ['is_active', 'is_core', 'is_elective', 'credits', 'semester', 'program', 'department']
    list_editable = ['is_active', 'is_core', 'is_elective']
    search_fields = ['code', 'title', 'description', 'program__name', 'department__name']
    prepopulated_fields = {'slug': ('title',)}
    fieldsets = (
        ('Basic Information', {
            'fields': ('code', 'title', 'slug', 'program', 'department')
        }),
        ('Academic Details', {
            'fields': ('credits', 'semester', 'hours_per_week', 'prerequisites')
        }),
        ('Content', {
            'fields': ('description', 'objectives', 'syllabus', 'textbooks')
        }),
        ('Settings', {
            'fields': ('is_active', 'is_core', 'is_elective')
        }),
    )


@admin.register(FacultyCourse)
class FacultyCourseAdmin(admin.ModelAdmin):
    list_display = ['faculty_name', 'course', 'is_primary', 'email', 'created_at']
    list_filter = ['is_primary', 'created_at', 'course__program', 'course__department']
    list_editable = ['is_primary']
    search_fields = ['faculty_name', 'course__title', 'email']
    fieldsets = (
        ('Basic Information', {
            'fields': ('faculty_name', 'course', 'email', 'image')
        }),
        ('Contact Information', {
            'fields': ('office_hours', 'office_location', 'bio')
        }),
        ('Settings', {
            'fields': ('is_primary',)
        }),
    )


@admin.register(CourseSchedule)
class CourseScheduleAdmin(admin.ModelAdmin):
    list_display = ['course', 'day_of_week', 'start_time', 'end_time', 'room', 'class_type', 'is_active']
    list_filter = ['day_of_week', 'class_type', 'is_active', 'course__program', 'course__department']
    list_editable = ['is_active']
    search_fields = ['course__title', 'room', 'building']
    fieldsets = (
        ('Course Information', {
            'fields': ('course',)
        }),
        ('Schedule Details', {
            'fields': ('day_of_week', 'start_time', 'end_time')
        }),
        ('Location', {
            'fields': ('room', 'building', 'class_type')
        }),
        ('Settings', {
            'fields': ('is_active',)
        }),
    ) 