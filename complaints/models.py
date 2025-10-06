from django.db import models
from django.contrib.auth.models import User
import uuid

def gen_code():
    return 'STU-' + uuid.uuid4().hex[:6].upper()

class Student(models.Model):
    name = models.CharField(max_length=120)
    code = models.CharField(max_length=20, unique=True, default=gen_code)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_students')

    def __str__(self):
        return f"{self.name} ({self.code})"

class Complaint(models.Model):
    STATUS_CHOICES = [
        ('Pending','Pending'),
        ('In Review','In Review'),
        ('Resolved','Resolved'),
        ('Rejected','Rejected'),
    ]
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='complaints')
    subject = models.CharField(max_length=200)
    description = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.subject} - {self.student.name}"
