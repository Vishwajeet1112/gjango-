from django.shortcuts import render
from .models import Student

# Create your views here.

def student_list(request):
    Students=Student.objects.all()
    return render(request, 'student_list.html' , {'Students': Students})