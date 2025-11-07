from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView
from django.contrib import messages
from django.utils import timezone
from django.db.models import Q
from .models import Event, EventCategory, EventRegistration, Calendar


class EventListView(ListView):
    """List all upcoming events"""
    model = Event
    template_name = 'events/event_list.html'
    context_object_name = 'events'
    paginate_by = 12

    def get_queryset(self):
        return Event.objects.filter(
            is_public=True,
            start_date__gte=timezone.now()
        ).select_related('category').order_by('start_date')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = EventCategory.objects.all()
        context['featured_events'] = Event.objects.filter(
            is_public=True, is_featured=True, start_date__gte=timezone.now()
        )[:3]
        context['ongoing_events'] = Event.objects.filter(
            is_public=True,
            start_date__lte=timezone.now(),
            end_date__gte=timezone.now()
        )[:5]
        return context


class EventDetailView(DetailView):
    """Individual event detail view"""
    model = Event
    template_name = 'events/event_detail.html'
    context_object_name = 'event'

    def get_queryset(self):
        return Event.objects.filter(is_public=True)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        event = self.get_object()
        
        # Related events
        context['related_events'] = Event.objects.filter(
            is_public=True,
            category=event.category
        ).exclude(id=event.id)[:3]
        
        # Upcoming events
        context['upcoming_events'] = Event.objects.filter(
            is_public=True,
            start_date__gte=timezone.now()
        ).exclude(id=event.id)[:5]
        
        return context


class CategoryDetailView(ListView):
    """Events filtered by category"""
    model = Event
    template_name = 'events/category_detail.html'
    context_object_name = 'events'
    paginate_by = 12

    def get_queryset(self):
        self.category = get_object_or_404(EventCategory, slug=self.kwargs['slug'])
        return Event.objects.filter(
            is_public=True,
            category=self.category,
            start_date__gte=timezone.now()
        ).select_related('category').order_by('start_date')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['category'] = self.category
        context['categories'] = EventCategory.objects.all()
        return context


def event_registration(request, slug):
    """Handle event registration"""
    event = get_object_or_404(Event, slug=slug, is_public=True)
    
    if not event.is_registration_open():
        messages.error(request, "Registration for this event is not available.")
        return redirect('events:event_detail', slug=slug)
    
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone', '')
        organization = request.POST.get('organization', '')
        dietary_restrictions = request.POST.get('dietary_restrictions', '')
        special_requirements = request.POST.get('special_requirements', '')
        
        if name and email:
            # Check if already registered
            if EventRegistration.objects.filter(event=event, email=email).exists():
                messages.error(request, "You are already registered for this event.")
            else:
                registration = EventRegistration.objects.create(
                    event=event,
                    name=name,
                    email=email,
                    phone=phone,
                    organization=organization,
                    dietary_restrictions=dietary_restrictions,
                    special_requirements=special_requirements
                )
                
                # Update participant count
                event.current_participants += 1
                event.save()
                
                messages.success(request, "Registration successful! You will receive a confirmation email.")
                return redirect('events:event_detail', slug=slug)
        else:
            messages.error(request, "Please fill in all required fields.")
    
    context = {
        'event': event,
    }
    return render(request, 'events/event_registration.html', context)


def calendar_view(request):
    """Academic calendar view"""
    current_month = request.GET.get('month', timezone.now().month)
    current_year = request.GET.get('year', timezone.now().year)
    
    calendar_events = Calendar.objects.filter(
        start_date__year=current_year,
        start_date__month=current_month
    ).order_by('start_date')
    
    context = {
        'calendar_events': calendar_events,
        'current_month': int(current_month),
        'current_year': int(current_year),
    }
    return render(request, 'events/calendar.html', context)


def search_events(request):
    """Search events by title, description, or location"""
    query = request.GET.get('q', '')
    events = []
    
    if query:
        events = Event.objects.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(location__icontains=query) |
            Q(organizer__icontains=query),
            is_public=True,
            start_date__gte=timezone.now()
        ).distinct().select_related('category').order_by('start_date')
    
    context = {
        'events': events,
        'query': query,
        'categories': EventCategory.objects.all(),
    }
    return render(request, 'events/search_results.html', context) 