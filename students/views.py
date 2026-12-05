from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import Student


# REGISTER
def register(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {
                'error': 'Username already exists'
            })

        user = User.objects.create_user(
            username=username,
            password=password
        )

        login(request, user)
        return redirect('home')

    return render(request, 'register.html')


# LOGIN
def user_login(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('home')

        return render(request, 'login.html', {
            'error': 'Invalid username or password'
        })

    return render(request, 'login.html')


# LOGOUT
@login_required
def user_logout(request):
    if request.method == 'POST':
        logout(request)

    return redirect('login')


# READ - DISPLAY STUDENTS
@login_required
def home(request):
    students = Student.objects.filter(user=request.user)

    return render(request, 'home.html', {
        'students': students
    })


# CREATE - ADD STUDENT
@login_required
def add_student(request):
    if request.method == 'POST':
        Student.objects.create(
            user=request.user,
            name=request.POST['name'],
            email=request.POST['email'],
            age=request.POST['age']
        )

        return redirect('home')

    return render(request, 'student_form.html')


# UPDATE - EDIT STUDENT
@login_required
def update_student(request, id):
    student = get_object_or_404(
        Student,
        id=id,
        user=request.user
    )

    if request.method == 'POST':
        student.name = request.POST['name']
        student.email = request.POST['email']
        student.age = request.POST['age']
        student.save()

        return redirect('home')

    return render(request, 'student_form.html', {
        'student': student
    })


# DELETE - DELETE STUDENT
@login_required
def delete_student(request, id):
    student = get_object_or_404(
        Student,
        id=id,
        user=request.user
    )

    if request.method == 'POST':
        student.delete()

    return redirect('home')