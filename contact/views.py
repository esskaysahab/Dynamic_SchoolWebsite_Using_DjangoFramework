from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from .models import Contact, Newsletter, FAQ, ContactInfo
from .forms import ContactForm, NewsletterForm


def contact(request):
    """Contact form view"""
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            contact = form.save()
            
            # Send email notification (optional)
            try:
                send_mail(
                    f'New Contact Form Submission: {contact.subject}',
                    f'Name: {contact.name}\nEmail: {contact.email}\nPhone: {contact.phone}\n\nMessage:\n{contact.message}',
                    settings.DEFAULT_FROM_EMAIL,
                    [settings.ADMIN_EMAIL] if hasattr(settings, 'ADMIN_EMAIL') else [settings.DEFAULT_FROM_EMAIL],
                    fail_silently=True,
                )
            except:
                pass  # Email sending failed, but don't break the form submission
            
            messages.success(request, 'Thank you for your message! We will get back to you soon.')
            return redirect('contact:contact')
    else:
        form = ContactForm()
    
    # Get contact information
    contact_info = ContactInfo.objects.filter(is_active=True)
    
    context = {
        'form': form,
        'contact_info': contact_info,
    }
    return render(request, 'contact/contact.html', context)


def newsletter_subscribe(request):
    """Newsletter subscription view"""
    if request.method == 'POST':
        form = NewsletterForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            
            # Check if already subscribed
            if Newsletter.objects.filter(email=email, is_active=True).exists():
                messages.warning(request, 'You are already subscribed to our newsletter!')
            else:
                # Deactivate any existing inactive subscription
                Newsletter.objects.filter(email=email).update(is_active=False)
                
                # Create new subscription
                newsletter = form.save()
                messages.success(request, 'Thank you for subscribing to our newsletter!')
            
            return redirect('contact:newsletter_subscribe')
    else:
        form = NewsletterForm()
    
    context = {
        'form': form,
    }
    return render(request, 'contact/newsletter.html', context)


def faq(request):
    """FAQ page view"""
    category = request.GET.get('category', '')
    
    if category:
        faqs = FAQ.objects.filter(category=category, is_active=True)
    else:
        faqs = FAQ.objects.filter(is_active=True)
    
    # Group FAQs by category
    faqs_by_category = {}
    for faq in faqs:
        category_name = faq.get_category_display()
        if category_name not in faqs_by_category:
            faqs_by_category[category_name] = []
        faqs_by_category[category_name].append(faq)
    
    context = {
        'faqs_by_category': faqs_by_category,
        'categories': FAQ.CATEGORY_CHOICES,
        'selected_category': category,
    }
    return render(request, 'contact/faq.html', context)


def contact_departments(request):
    """Contact departments page"""
    departments = ContactInfo.objects.filter(is_active=True)
    
    context = {
        'departments': departments,
    }
    return render(request, 'contact/departments.html', context)


def unsubscribe(request, email):
    """Newsletter unsubscribe view"""
    try:
        newsletter = Newsletter.objects.get(email=email, is_active=True)
        newsletter.is_active = False
        newsletter.save()
        messages.success(request, 'You have been successfully unsubscribed from our newsletter.')
    except Newsletter.DoesNotExist:
        messages.error(request, 'Invalid unsubscribe link.')
    
    return redirect('core:home') 