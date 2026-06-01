from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to the Shop Home Page!")

def product(request):
    return HttpResponse("This is the Product Page of the Shop.")  