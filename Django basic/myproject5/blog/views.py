from django.shortcuts import render
from datetime import datetime
# Create your views here.


class user:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def home(request):
        context = {
        "name": "Vishwjait kumar",
        "age": 20,
        "skills": ["Python", "Django", "JavaScript", "ReactJS"],
        "user": user("Vishwajit", 20),
        "blog": {
            "title": "My first blog",
            "content": "<b>This is my first blog post.</b>",
            "created_at": datetime(2025, 8, 10, 2, 30)
        },
        "empty_value": None
    } 
        return render(request, "blog/home.html", context)  

