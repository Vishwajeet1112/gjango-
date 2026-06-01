# from django.contrib import admin
# from contact.models import Contact
# # Register your models here.

# @admin.site.register(Contact)
# class ContactAdmin(admin.ModelAdmin):
#     list_display = ['name', 'message']
#     search_fields = ['name', 'message']


from django.contrib import admin
from contact.models import Contact

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['name', 'message']
    search_fields = ['name', 'message']