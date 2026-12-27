from django.shortcuts import render
from django.http import HttpResponse
from django.core.mail import send_mail, EmailMessage,EmailMultiAlternatives
from django.conf import settings
from .forms import ContactForm

# Home Page
def home(request):
return render(request, 'home.html')

# 1. Simple Email
def send_simple_email(request):
send_mail(
subject='Simple Email',
message='This is a simple email from Django project.',
from_email=settings.EMAIL_HOST_USER,
recipient_list=['receiver@gmail.com'],
)
return HttpResponse("Simple Email Sent!&quot")