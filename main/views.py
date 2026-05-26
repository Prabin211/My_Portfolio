from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings

# Create your views here.
def home(request):
    return render(request,'home.html')

def about(request):
    return render(request, 'about.html')

def projects(request):
    return render(request, 'projects.html')

def experience(request):
    return render(request, 'experience.html')

def techstack(request):
    return render(request, 'techstack.html')

def contact(request):

    success = False

    if request.method == "POST":

        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        full_message = f"""
        Name: {name}

        Email: {email}

        Message:
        {message}
        """

        send_mail(
            subject=f"Portfolio Contact From {name}",
            message=full_message,
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=['prabindewan08@gmail.com'],
        )

        success = True

    return render(request, 'contact.html', {
        'success': success
    })