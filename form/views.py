from django.shortcuts import render
from .models import Student

def login_view(request):
    message = ""

    if request.method == "POST":
        name = request.POST.get("name")
        age = request.POST.get("age")
        email = request.POST.get("email")
        password = request.POST.get("password")
        Student.objects.create(
            name=name,
            age=age,
            email=email,
            password=password
        )

        message = "Student saved successfully!"

    return render(request, "form/index.html", {"message": message})
