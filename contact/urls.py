from django.urls import path
from . import views

app_name = 'contact'

urlpatterns = [
    path('', views.contact, name='contact'),
    path('newsletter/', views.newsletter_subscribe, name='newsletter'),
    path('faq/', views.faq, name='faq'),
    path('departments/', views.contact_departments, name='departments'),
    path('unsubscribe/<str:email>/', views.unsubscribe, name='unsubscribe'),
] 