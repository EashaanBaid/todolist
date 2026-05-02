from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib import messages

from .models import Task
from .forms import TaskForm


# -------- AUTH --------
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)

            messages.success(request, "Account created successfully!!")

            return redirect('list')
    else:
        form = UserCreationForm()

    return render(request, 'registration/register.html', {'form': form})


# -------- TASK LIST + CREATE --------
@login_required
def task_list(request):
    tasks = Task.objects.filter(user=request.user, completed=False)

    if request.method == 'POST':
        print("POST HIT")
        print("POST DATA:", request.POST)

        form = TaskForm(request.POST)

        if form.is_valid():
            print("FORM VALID")

            task = form.save(commit=False)
            task.user = request.user
            task.save()

            print("TASK SAVED")

            return redirect('list')
        else:
            print("FORM ERRORS:", form.errors)

    else:
        form = TaskForm()

    return render(request, 'tasks/list.html', {
        'tasks': tasks,
        'form': form,
        'page_title': 'To-Do List'
    })


# -------- CREATE --------
@login_required
def create_task(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user   # 🔥 important
            task.save()
            return redirect('list')
    else:
        form = TaskForm()

    return render(request, 'tasks/form.html', {'form': form})


# -------- UPDATE --------
@login_required
def update_task(request, pk):
    task = get_object_or_404(Task, id=pk, user=request.user)

    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('list')   # important
    else:
        form = TaskForm(instance=task)

    return render(request, 'tasks/update.html', {'form': form})


# -------- DELETE --------
@login_required
def delete_task(request, pk):
    task = get_object_or_404(Task, id=pk, user=request.user)

    if request.method == 'POST':
        task.delete()
        return redirect(request.META.get('HTTP_REFERER', 'list'))

    return render(request, 'tasks/delete.html', {'task': task})


# -------- FILTERS --------
def all_tasks(request):
    tasks = Task.objects.all()
    return render(request, 'tasks/list.html', {'tasks': tasks})

@login_required
def completed_tasks(request):
    tasks = Task.objects.filter(user=request.user, completed=True)

    form = TaskForm()  # important if template expects it

    return render(request, 'tasks/list.html', {
        'tasks': tasks,
        'form': form,
        'page_title': 'Completed'
    })
@login_required
def toggle_complete(request, pk):
    task = get_object_or_404(Task, id=pk, user=request.user)
    task.completed = not task.completed
    task.save()
    return redirect('list')



