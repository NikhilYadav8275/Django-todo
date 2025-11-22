from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from .models import Task

def home(request):
    task = Task.objects.filter(is_completed = False)
    completed_task = Task.objects.filter(is_completed = True)
    context = {
        'tasks' : task,
        'completed_task' : completed_task
    }
    return render(request,'home.html',context)

def addTask(request):
    if request.method == 'POST':
        task_name = request.POST['task']
        task = Task.objects.create(task_name=task_name)
        task.save()
    return redirect('home')

def mark_as_done(request,pk):
    task = get_object_or_404(Task,pk=pk)
    task.is_completed = True
    task.save()
    return redirect('home')

def mark_as_undone(request,pk):
    task = get_object_or_404(Task,pk=pk)
    task.is_completed = False
    task.save()
    return redirect('home')

def updateTask(request,pk):
    task = get_object_or_404(Task,pk=pk)
    if request.method == 'POST':
        input = request.POST['task']
        task.task_name = input
        task.save()
        return redirect('home')
    else:
      context = {
        'task':task
    }
    return render(request,'edit.html',context)

def deleteTask(request,pk):
    task = get_object_or_404(Task,pk=pk)
    task.delete()
    return redirect('home')
    
