from django.shortcuts import render, redirect
from .forms import StudentForm

def student_create(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('thank_you')   # redirect after submit
    else:
        form = StudentForm()

    return render(request, 'student_form.html', {'form': form})


def thank_you(request):
    return render(request, 'thank_you.html')