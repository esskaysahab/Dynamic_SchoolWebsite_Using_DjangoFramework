from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('faculty/', views.faculty_list, name='faculty_list'),
    path('faculty/<int:pk>/', views.faculty_detail, name='faculty_detail'),
    path('achievements/', views.AchievementListView.as_view(), name='achievements'),
    path('achievements/<int:pk>/', views.achievement_detail, name='achievement_detail'),
] 