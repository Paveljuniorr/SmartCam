from django.contrib import admin
from .models import Student, Complaint

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name','code','created_by')
    search_fields = ('name','code','created_by__username')

@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):
    list_display = ('subject','student','status','created_at')
    list_filter = ('status',)
    search_fields = ('subject','student__name')
