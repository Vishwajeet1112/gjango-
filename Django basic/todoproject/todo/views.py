from django.shortcuts import render, redirect, get_object_or_404
from .models import Task


def task_list(request):
    tasks = Task.objects.all().order_by('-created_at')
    return render(request, 'todo/task_list.html', {'tasks': tasks})


def task_create(request):
    error = None

    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        uploaded_file = request.FILES.get('uploaded_file')

        if title:
            Task.objects.create(
                title=title,
                description=description,
                uploaded_file=uploaded_file
            )
            return redirect('todo:task_list')
        else:
            error = "Title cannot be empty."

    return render(request, 'todo/add_task.html', {'error': error})


def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk)

    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        completed = request.POST.get('completed') == 'on'
        uploaded_file = request.FILES.get('uploaded_file')

        if title:
            task.title = title
            task.description = description
            task.completed = completed

            if uploaded_file:
                task.uploaded_file = uploaded_file

            task.save()
            return redirect('todo:task_list')

    return render(request, 'todo/task_form.html', {'task': task})


def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)

    if request.method == 'POST':
        task.delete()
        return redirect('todo:task_list')

    return render(request, 'todo/delete_task.html', {'task': task})


def task_toggle_complete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.completed = not task.completed
    task.save()
    return redirect('todo:task_list')