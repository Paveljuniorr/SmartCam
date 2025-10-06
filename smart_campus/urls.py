from django.contrib import admin
from django.urls import path
from complaints import views
from django.shortcuts import redirect

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', lambda request: redirect('/admin/')), # Redirect root URL to admin
    path('', views.home, name='home'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin/create-student/', views.create_student, name='create_student'),
    path('admin/students/', views.list_students, name='list_students'),
    path('student-login/', views.student_login, name='student_login'),
    path('student/logout/', views.student_logout, name='student_logout'),
    path('student/dashboard/', views.student_dashboard, name='student_dashboard'),
]
