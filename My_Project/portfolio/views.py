from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings

def home(request):
    success = False

    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        subject = request.POST.get("subject")
        message = request.POST.get("message")

        full_message = f"""
You have received a new message from your portfolio website.

Name: {name}

Email: {email}

Subject: {subject}

Message:
{message}
"""

        try:
            result = send_mail(
                subject,
                full_message,
                settings.EMAIL_HOST_USER,
                [settings.EMAIL_HOST_USER],
                fail_silently=False,
            )

            print("Email send result:", result)

            if result == 1:
                success = True
            else:
                success = False

        except Exception as e:
            print("EMAIL ERROR:", e)
            success = False

    return render(request, "portfolio/home.html", {"success": success})