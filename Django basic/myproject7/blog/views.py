from django.shortcuts import render
from datetime import datetime   

# Create your views here.
def blog_list(request):
    blog = [
        {
            "title": "First Blog",
            "is_featured": False,
            "author": "John Doe",
            "content": "This is the content of the first blog.",
            "created_at": datetime(2024, 6, 1, 10, 0),
        },
        {
            "title": "Second Blog",
            "is_featured": True,
            "author": "Jane Smith",
            "content": "This is the content of the second blog.",
            "created_at": datetime(2024, 6, 2, 12, 30),
        },
        {
            "title": "Third Blog",
            "is_featured": False,
            "author": "Alice Johnson",
            "content": "This is the content of the third blog.",
            "created_at": datetime(2024, 6, 3, 15, 45),
        },
    ]
    context = {
        "blogs": blog,
        "today": datetime.now(),
        "html_code": "<h1>This is a heading</h1><p>This is a paragraph.</p>",

    }
    return render(request, 'blog/Blog_list.html', context)
