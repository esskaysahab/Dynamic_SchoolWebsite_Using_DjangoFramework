from django.urls import path
from . import views

app_name = 'courses'

urlpatterns = [
    path('departments/', views.DepartmentListView.as_view(), name='department_list'),
    path('department/<slug:slug>/', views.DepartmentDetailView.as_view(), name='department_detail'),
    path('programs/', views.ProgramListView.as_view(), name='program_list'),
    path('program/<slug:slug>/', views.ProgramDetailView.as_view(), name='program_detail'),
    path('courses/', views.CourseListView.as_view(), name='course_list'),
    path('course/<slug:slug>/', views.CourseDetailView.as_view(), name='course_detail'),
    path('search/', views.search_courses, name='search_courses'),
    path('schedule/', views.course_schedule, name='schedule'),
] 