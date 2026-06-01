from django.shortcuts import render

# Create your views here.

def base(request):
    return render(request, 'base.html')

def blog(request):
    students = [
        {'name': 'Alice', 'age': 20, 'class': 'A'},
        {'name': 'Bob', 'age': 22, 'class': 'B'},
        {'name': 'Charlie', 'age': 21, 'class': 'A'},
    ]
    return render(request, 'blogs/blog.html', {'students': students})