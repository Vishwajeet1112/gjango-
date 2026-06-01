from django.shortcuts import render
from datetime import datetime

# Create your views here.

def blog_details(request):
    post = {
        "title": "My first blog post",
        "description": "This is my first blog post. I am excited to share my thoughts and ideas with the world.",
        "author": None,
        "created_at": datetime(2026, 6, 1, 12, 3, 1),
        "comments_count": 5,
        "tags": ["django", "python", "web development", "programming"],
        "price": 100,
        "number": 63
    }

    return render(request, 'blog/blog_details.html', {"post": post})