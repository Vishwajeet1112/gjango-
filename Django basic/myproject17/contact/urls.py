from django.urls import path
from . import views

urlpatterns = [
    path('', views.contact_form, name='contact'),
    path('submit/', views.submit_contact_form, name='submit_contact_form'),
]