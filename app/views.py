from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Contact

# Create your views here.
def home(request):
    return render(request, "home.html")




def contact_view(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        subject = request.POST.get("subject")
        message = request.POST.get("message")

        # basic validation
        if name and email and message:
            Contact.objects.create(
                name=name,
                email=email,
                subject=subject,
                message=message
            )
            messages.success(request, "Your message has been sent successfully.")
            return redirect("contact")
        else:
            messages.error(request, "Please fill all required fields.")

    return render(request, "/")
