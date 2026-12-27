from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login, logout
from .models import Subject, StudyTask
from .forms import StudyTaskForm, SubjectForm

# --- Authentication ---
def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'signup.html', {'form': form})

def custom_logout(request):
    logout(request)
    return redirect('home')

# --- Dashboard ---
@login_required
def home(request):
    user = request.user
    subjects = Subject.objects.filter(user=user)
    pending_tasks = StudyTask.objects.filter(user=user, is_done=False)
    context = {
        'subjects': subjects,
        'total_subjects': subjects.count(),
        'pending_tasks': pending_tasks,
    }
    return render(request, 'home.html', context)

# --- Study Planner (Tasks) ---
@login_required
def task_list(request):
    tasks = StudyTask.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'tasks.html', {'tasks': tasks})

@login_required
def task_create(request):
    if request.method == 'POST':
        form = StudyTaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            return redirect('task_list')
    else:
        form = StudyTaskForm()
    return render(request, 'task_form.html', {'form': form, 'title': 'Add New Task'})

@login_required
def task_update(request, pk):
    task = get_object_or_404(StudyTask, pk=pk, user=request.user)
    if request.method == 'POST':
        form = StudyTaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = StudyTaskForm(instance=task)
    return render(request, 'task_form.html', {'form': form, 'title': 'Edit Task'})

@login_required
def task_delete(request, pk):
    task = get_object_or_404(StudyTask, pk=pk, user=request.user)
    if request.method == 'POST':
        task.delete()
        return redirect('task_list')
    return render(request, 'task_confirm_delete.html', {'task': task})

@login_required
def task_toggle(request, pk):
    task = get_object_or_404(StudyTask, pk=pk, user=request.user)
    task.is_done = not task.is_done
    task.save()
    return redirect('task_list')

# --- Subject Management ---
@login_required
def subject_list(request):
    subjects = Subject.objects.filter(user=request.user)
    return render(request, 'subjects.html', {'subjects': subjects})

@login_required
def subject_add(request):
    if request.method == 'POST':
        form = SubjectForm(request.POST)
        if form.is_valid():
            subject = form.save(commit=False)
            subject.user = request.user
            subject.save()
            return redirect('subject_list')
    else:
        form = SubjectForm()
    return render(request, 'subject_form.html', {'form': form, 'title': 'Add New Subject'})

@login_required
def subject_delete(request, pk):
    subject = get_object_or_404(Subject, pk=pk, user=request.user)
    if request.method == 'POST':
        subject.delete()
        return redirect('subject_list')
    return render(request, 'subject_confirm_delete.html', {'subject': subject})