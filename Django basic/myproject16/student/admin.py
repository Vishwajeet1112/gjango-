from django.contrib import admin
from student.models import student

# Register your models here.

@admin.register(student)
class studentAdmin(admin.ModelAdmin):  
    list_display = ['id', 'name', 'age', 'city']
    search_fields = ['name', 'city']
    list_filter = ['age', 'age']

