from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from .models import Student, Complaint
from django.contrib.auth.models import User
from django.shortcuts import redirect

def home(request):
    return redirect('/admin/')


def home(request):
    return redirect('student_login')

def staff_required(view_func):
    decorated = user_passes_test(lambda u: u.is_active and u.is_staff)(view_func)
    return decorated

def student_login(request):
    error = ''
    if request.method == 'POST':
        code = request.POST.get('code','').strip()
        try:
            student = Student.objects.get(code__iexact=code)
            request.session['student_id'] = student.id
            return redirect('student_dashboard')
        except Student.DoesNotExist:
            error = 'Invalid code. Please ask your administrator for the correct code.'
    return render(request, 'complaints/student_login.html', {'error': error})

def student_logout(request):
    try:
        del request.session['student_id']
    except KeyError:
        pass
    return redirect('student_login')

def student_dashboard(request):
    student_id = request.session.get('student_id')
    if not student_id:
        return redirect('student_login')
    student = get_object_or_404(Student, id=student_id)
    success = ''
    if request.method == 'POST':
        subject = request.POST.get('subject','').strip()
        description = request.POST.get('description','').strip()
        if not subject or not description:
            messages.error(request, 'Please fill all fields.')
        else:
            Complaint.objects.create(student=student, subject=subject, description=description)
            success = 'Complaint successfully sent and under review by the administration.'
    complaints = student.complaints.order_by('-created_at')
    return render(request, 'complaints/student_dashboard.html', {'student': student, 'complaints': complaints, 'success': success})

@login_required
@staff_required
def admin_dashboard(request):
    students = Student.objects.all().order_by('-id')
    complaints = Complaint.objects.select_related('student').order_by('-created_at')[:100]
    return render(request, 'complaints/admin_dashboard.html', {'students': students, 'complaints': complaints})

@login_required
@staff_required
def create_student(request):
    new_code = None
    if request.method == 'POST':
        name = request.POST.get('name','').strip()
        if not name:
            messages.error(request, 'Student name is required')
        else:
            s = Student.objects.create(name=name, created_by=request.user)
            new_code = s.code
            messages.success(request, f'Student {s.name} created with code {new_code}')
    students = Student.objects.filter(created_by=request.user)
    return render(request, 'complaints/create_student.html', {'students': students, 'new_code': new_code})

@login_required
@staff_required
def list_students(request):
    students = Student.objects.all().order_by('-id')
    return render(request, 'complaints/list_students.html', {'students': students})
