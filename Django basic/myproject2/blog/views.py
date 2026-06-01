from django.http import HttpResponse

def post_deatils(request, post_id):
    return HttpResponse(f"<h1>Show Blog Post {post_id}</h1>")

def user_profile(request, username):
    return HttpResponse(f"<h1>Show User Profile : {username}</h1>")

def article_yrear(request, year):
    return HttpResponse(f'<h1>Show article for year : {year}</h1>')

# def article_deatils(request, year, month):
#     return HttpResponse(f'<h1>Show article for year : {year} and month : {month}</h1>')

def article_deatils(request, **kwargs):
    return HttpResponse(f'<h1>Show article for Data : {kwargs}</h1>')