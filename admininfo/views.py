from django.shortcuts import render, redirect, get_object_or_404
from .models import Tasks
from .forms import TaskForm


def admin_info_view(request):

    task_list = Tasks.objects.all().order_by('-id')

    return render(request, 'admin_info.html', {'task_list': task_list})


def add_task(request):

    if request.method == "POST":
        form = TaskForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('admin_info')

    else:
        form = TaskForm()

    return render(request, 'add_task.html', {'form': form})


def edit_task(request, id):

    task = get_object_or_404(Tasks, id=id)

    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)

        if form.is_valid():
            form.save()
            return redirect('admin_info')

    else:
        form = TaskForm(instance=task)

    return render(request, 'update.html', {'form': form})


def delete_task(request, id):

    task = get_object_or_404(Tasks, id=id)

    task.delete()

    return redirect('admin_info')