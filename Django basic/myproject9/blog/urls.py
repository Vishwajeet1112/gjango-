from django.urls import path
from . import views

urlpatterns = [
    path('', views.base, name='blog-home'),
    path('blog/', views.blog, name='blog'),   
]