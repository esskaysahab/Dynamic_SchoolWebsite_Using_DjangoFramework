from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView
from django.db.models import Q
from .models import Department, Program, Course, FacultyCourse, CourseSchedule


class DepartmentListView(ListView):
    """List all departments"""
    model = Department
    template_name = 'courses/department_list.html'
    context_object_name = 'departments'


class DepartmentDetailView(DetailView):
    """Individual department detail view"""
    model = Department
    template_name = 'courses/department_detail.html'
    context_object_name = 'department'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        department = self.get_object()
        context['programs'] = Program.objects.filter(
            department=department, is_active=True
        )
        context['courses'] = Course.objects.filter(
            department=department, is_active=True
        )[:10]
        return context


class ProgramListView(ListView):
    """List all programs"""
    model = Program
    template_name = 'courses/program_list.html'
    context_object_name = 'programs'
    paginate_by = 12

    def get_queryset(self):
        return Program.objects.filter(is_active=True).select_related('department')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['departments'] = Department.objects.all()
        return context


class ProgramDetailView(DetailView):
    """Individual program detail view"""
    model = Program
    template_name = 'courses/program_detail.html'
    context_object_name = 'program'

    def get_queryset(self):
        return Program.objects.filter(is_active=True)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        program = self.get_object()
        
        # Get courses by semester
        courses_by_semester = {}
        for course in Course.objects.filter(program=program, is_active=True):
            semester = course.get_semester_display()
            if semester not in courses_by_semester:
                courses_by_semester[semester] = []
            courses_by_semester[semester].append(course)
        
        context['courses_by_semester'] = courses_by_semester
        context['total_credits'] = sum(course.credits for course in Course.objects.filter(program=program, is_active=True))
        return context


class CourseListView(ListView):
    """List all courses"""
    model = Course
    template_name = 'courses/course_list.html'
    context_object_name = 'courses'
    paginate_by = 20

    def get_queryset(self):
        return Course.objects.filter(is_active=True).select_related('program', 'department')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['departments'] = Department.objects.all()
        context['programs'] = Program.objects.filter(is_active=True)
        return context


class CourseDetailView(DetailView):
    """Individual course detail view"""
    model = Course
    template_name = 'courses/course_detail.html'
    context_object_name = 'course'

    def get_queryset(self):
        return Course.objects.filter(is_active=True)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        course = self.get_object()
        
        # Get faculty for this course
        context['faculty'] = FacultyCourse.objects.filter(course=course)
        
        # Get schedule for this course
        context['schedules'] = CourseSchedule.objects.filter(course=course, is_active=True)
        
        # Related courses
        context['related_courses'] = Course.objects.filter(
            program=course.program,
            is_active=True
        ).exclude(id=course.id)[:5]
        
        return context


def search_courses(request):
    """Search courses by title, code, or description"""
    query = request.GET.get('q', '')
    courses = []
    
    if query:
        courses = Course.objects.filter(
            Q(title__icontains=query) |
            Q(code__icontains=query) |
            Q(description__icontains=query) |
            Q(prerequisites__icontains=query),
            is_active=True
        ).distinct().select_related('program', 'department')
    
    context = {
        'courses': courses,
        'query': query,
        'departments': Department.objects.all(),
        'programs': Program.objects.filter(is_active=True),
    }
    return render(request, 'courses/search_results.html', context)


def course_schedule(request):
    """Display course schedules"""
    department_id = request.GET.get('department')
    program_id = request.GET.get('program')
    
    schedules = CourseSchedule.objects.filter(is_active=True).select_related('course', 'course__program', 'course__department')
    
    if department_id:
        schedules = schedules.filter(course__department_id=department_id)
    
    if program_id:
        schedules = schedules.filter(course__program_id=program_id)
    
    # Group by day
    schedules_by_day = {}
    for schedule in schedules:
        day = schedule.get_day_of_week_display()
        if day not in schedules_by_day:
            schedules_by_day[day] = []
        schedules_by_day[day].append(schedule)
    
    context = {
        'schedules_by_day': schedules_by_day,
        'departments': Department.objects.all(),
        'programs': Program.objects.filter(is_active=True),
        'selected_department': department_id,
        'selected_program': program_id,
    }
    return render(request, 'courses/schedule.html', context) 