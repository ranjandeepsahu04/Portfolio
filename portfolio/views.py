from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.http import FileResponse, Http404
from .models import *

def home(request):
    # Get all data from database
    projects = Project.objects.filter(featured=True)[:6]  # Get featured projects
    skill_categories = SkillCategory.objects.all().prefetch_related('skills')
    certificates = Certificate.objects.filter(featured=True)[:6]
    achievements = Achievement.objects.filter(featured=True)[:4]
    
    # Try to get About info, if not exists, create default context
    try:
        about = About.objects.first()
    except:
        about = None
    
    # Handle contact form submission
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        
        if name and email and subject and message:
            ContactMessage.objects.create(
                name=name,
                email=email,
                subject=subject,
                message=message
            )
            
            # Send Notification Email to Owner
            send_mail(
                subject=f"New Portfolio Message: {subject}",
                message=f"You received a new message from {name} ({email}):\n\n{message}",
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[settings.EMAIL_HOST_USER],
                fail_silently=True,
            )
            
            # Send Confirmation Email to User
            send_mail(
                subject="Thank you for contacting me!",
                message=f"Hi {name},\n\nThank you for reaching out! I've received your message regarding '{subject}' and will get back to you as soon as possible.\n\nBest regards,\nRanjandeep Sahu",
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[email],
                fail_silently=True,
            )

            messages.success(request, 'Thank you for your message! I\'ll get back to you soon.')
            return redirect('home')
        else:
            messages.error(request, 'Please fill in all fields.')
    
    context = {
        'projects': projects,
        'skill_categories': skill_categories,
        'certificates': certificates,
        'achievements': achievements,
        'about': about,
    }
    return render(request, 'home.html', context)

def resume_view(request):
    try:
        about = About.objects.first()
        if about and about.resume_file:
            return FileResponse(about.resume_file.open('rb'), content_type='application/pdf')
    except Exception:
        pass
    raise Http404("Resume not found")