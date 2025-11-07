from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView
from .models import SiteSettings, HomePage, Testimonial, Faculty, Achievement


def home(request):
    """Homepage view"""
    try:
        homepage = HomePage.objects.first()
    except HomePage.DoesNotExist:
        homepage = None
    
    try:
        site_settings = SiteSettings.objects.first()
    except SiteSettings.DoesNotExist:
        site_settings = None
    
    testimonials = Testimonial.objects.filter(is_active=True)[:3]
    faculty = Faculty.objects.filter(is_active=True)[:6]
    achievements = Achievement.objects.filter(is_featured=True)[:4]
    
    context = {
        'homepage': homepage,
        'site_settings': site_settings,
        'testimonials': testimonials,
        'faculty': faculty,
        'achievements': achievements,
    }
    return render(request, 'core/home.html', context)


def about(request):
    """About page view"""
    try:
        site_settings = SiteSettings.objects.first()
    except SiteSettings.DoesNotExist:
        site_settings = None
    
    faculty = Faculty.objects.filter(is_active=True)
    achievements = Achievement.objects.all()[:10]
    
    context = {
        'site_settings': site_settings,
        'faculty': faculty,
        'achievements': achievements,
    }
    return render(request, 'core/about.html', context)


def faculty_list(request):
    """Faculty listing page"""
    faculty = Faculty.objects.filter(is_active=True)
    
    context = {
        'faculty': faculty,
    }
    return render(request, 'core/faculty_list.html', context)


def faculty_detail(request, pk):
    """Individual faculty member detail page"""
    faculty_member = get_object_or_404(Faculty, pk=pk, is_active=True)
    
    context = {
        'faculty_member': faculty_member,
    }
    return render(request, 'core/faculty_detail.html', context)


class AchievementListView(ListView):
    """Achievements listing page"""
    model = Achievement
    template_name = 'core/achievements.html'
    context_object_name = 'achievements'
    paginate_by = 12


def achievement_detail(request, pk):
    """Individual achievement detail page"""
    achievement = get_object_or_404(Achievement, pk=pk)
    
    context = {
        'achievement': achievement,
    }
    return render(request, 'core/achievement_detail.html', context) 