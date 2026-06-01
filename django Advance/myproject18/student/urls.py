from django.urls import path
from . import views

urlpatterns = [
    path('', views.student_create, name='Student_Create'),
    path('thank-you/', views.thank_you, name='thank_you'),
]