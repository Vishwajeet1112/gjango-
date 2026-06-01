from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Contact

def contact_form(request):
    return render(request, 'contact_form.html')


def submit_contact_form(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        message = request.POST.get('message')
        uploaded_file = request.FILES.get('uploaded_file')

        if name and message:
            Contact.objects.create(
                name=name,
                message=message,
                uploaded_file=uploaded_file
            )
            return HttpResponse(f'Thank you {name} for your message!')
            # OR better:
            # return redirect('contact')

        else:
            return HttpResponse('Please provide both name and message.', status=400)

    return redirect('contact')
    return redirect('contact')