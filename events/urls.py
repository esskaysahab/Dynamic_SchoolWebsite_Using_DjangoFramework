from django.urls import path
from . import views

app_name = 'events'

urlpatterns = [
    path('', views.EventListView.as_view(), name='event_list'),
    path('search/', views.search_events, name='search_events'),
    path('category/<slug:slug>/', views.CategoryDetailView.as_view(), name='category_detail'),
    path('event/<slug:slug>/', views.EventDetailView.as_view(), name='event_detail'),
    path('event/<slug:slug>/register/', views.event_registration, name='event_registration'),
    path('calendar/', views.calendar_view, name='calendar'),
] 