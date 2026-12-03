
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.utils import timezone
from django.db.models import Q, Case, When, Value, IntegerField
from django.contrib import messages

from .models import Task
from .forms import TaskForm


@login_required
def task_list(request):
    tasks = Task.objects.filter(user=request.user)

    status = request.GET.get('status')
    priority = request.GET.get('priority')
    search_query = request.GET.get('search', '')
    sort_by = request.GET.get('sort', '')

    # Filter by status
    if status:
        tasks = tasks.filter(status=status)

    # Filter by priority
    if priority:
        tasks = tasks.filter(priority=priority)

    # Search by title or description
    if search_query:
        tasks = tasks.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query)
        )

    # Sort by selected option
    if sort_by == 'due_date':
        tasks = tasks.order_by('due_date')

    elif sort_by == '-due_date':
        tasks = tasks.order_by('-due_date')

    elif sort_by == 'priority':
        tasks = tasks.annotate(
            priority_order=Case(
                When(priority='High', then=Value(1)),
                When(priority='Medium', then=Value(2)),
                When(priority='Low', then=Value(3)),
                output_field=IntegerField(),
            )
        ).order_by('priority_order')

    elif sort_by == 'created_at':
        tasks = tasks.order_by('created_at')

    elif sort_by == '-created_at':
        tasks = tasks.order_by('-created_at')
    else:
        tasks = tasks.order_by('-created_at', '-id')    

    paginator = Paginator(tasks, 6)
    page_obj = paginator.get_page(request.GET.get('page'))

    context = {
        'tasks': page_obj,
        'selected_status': status,
        'selected_priority': priority,
        'search_query': search_query,
        'selected_sort': sort_by,
        'today': timezone.localdate(),
        'paginator': paginator,
        'page_number': page_obj.number,
        'page_obj': page_obj,

    }

    return render(request, 'tasks/task_list.html', context)


@login_required
def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)

        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            messages.success(request, 'Task created successfully!')
            return redirect('task_list')
    else:
        form = TaskForm()

    return render(request, 'tasks/task_form.html', {'form': form})


@login_required
def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)

    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)

        if form.is_valid():
            form.save()
            messages.success(request, 'Task updated successfully!')
            return redirect('task_list')
    else:
        form = TaskForm(instance=task)

    return render(request, 'tasks/task_form.html', {
        'form': form,
        'title': 'Edit Task'
    })


@login_required
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)

    if request.method == 'POST':
        task.delete()
        messages.success(request, 'Task deleted successfully!')
        return redirect('task_list')

    return render(request, 'tasks/task_confirm_delete.html', {
        'task': task
    })


@login_required
def update_task_status(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)

    if request.method == 'POST':
        new_status = request.POST.get('status')

        if new_status in ['Pending', 'In Progress', 'Completed']:
            task.status = new_status
            task.save()
            messages.success(request, 'Task status updated successfully!')

    return redirect('task_list')
