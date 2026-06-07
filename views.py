from django.shortcuts import render, redirect
from .models import Admin, Student

def login_view(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")
        user_type = request.POST.get("user_type")

        if user_type == "admin":
            try:
                user = Admin.objects.get(email=email, password=password)
                request.session['user'] = user.email
                request.session['role'] = 'admin'
                return redirect('admin_dashboard')
            except Admin.DoesNotExist:
                return render(request, 'login.html', {'error': 'Invalid Admin Credentials'})

        elif user_type == "student":
            try:
                user = Student.objects.get(email=email, password=password)
                request.session['user'] = user.email
                request.session['role'] = 'student'
                return redirect('student_dashboard')
            except Student.DoesNotExist:
                return render(request, 'login.html', {'error': 'Invalid Student Credentials'})

    return render(request, 'login.html')


def admin_dashboard(request):
    return render(request, 'admin_dashboard.html')


def student_dashboard(request):
    return render(request, 'student_dashboard.html')


def logout_view(request):
    request.session.flush()
    return redirect('login')