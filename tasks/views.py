from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from accounts.decorators import employee_required, manager_required
from .models import Task, ActivityLog
from notifications.models import Notification


# ================= EMPLOYEE =================

@login_required
@employee_required
def employee_task_list(request):
    tasks = Task.objects.filter(assigned_to=request.user)
    return render(request, 'tasks/employee_task_list.html', {'tasks': tasks})


@login_required
@employee_required
def update_task_status(request, task_id):
    task = get_object_or_404(Task, id=task_id, assigned_to=request.user)

    if request.method == 'POST':
        old_status = task.status
        new_status = request.POST.get('status')

        if old_status != new_status:
            ActivityLog.objects.create(
                user=request.user,
                task=task,
                old_status=old_status,
                new_status=new_status
            )

        task.status = new_status
        task.save()
        return redirect('employee_tasks')

    return render(request, 'tasks/update_task_status.html', {'task': task})




# ================= MANAGER =================

@login_required
@manager_required
def manager_task_list(request):
    tasks = Task.objects.filter(project__manager=request.user)
    return render(request, 'tasks/manager_task_list.html', {'tasks': tasks})

