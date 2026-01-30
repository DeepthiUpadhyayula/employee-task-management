import json
import csv
from openpyxl import Workbook

from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.utils.timezone import now
from django.db.models import Count

from tasks.models import Task
from accounts.decorators import manager_required


# ===================== ANALYTICS DASHBOARD =====================

@login_required
def dashboard(request):
    total_tasks = Task.objects.count()
    completed_tasks = Task.objects.filter(status='DONE').count()
    pending_tasks = Task.objects.exclude(status='DONE').count()
    overdue_tasks = Task.objects.filter(
        status__in=['TODO', 'IN_PROGRESS'],
        deadline__lt=now().date()
    ).count()

    completion_percent = int((completed_tasks / total_tasks) * 100) if total_tasks else 0

    status_chart = list(
        Task.objects.values('status').annotate(count=Count('id'))
    )

    project_chart = list(
        Task.objects.values('project__name').annotate(count=Count('id'))
    )

    return render(request, 'analytics/dashboard.html', {
        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
        'pending_tasks': pending_tasks,
        'overdue_tasks': overdue_tasks,
        'completion_percent': completion_percent,
        'status_chart': json.dumps(status_chart),
        'project_chart': json.dumps(project_chart),
    })


# ===================== CSV EXPORT =====================

@login_required
@manager_required
def export_tasks_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="tasks_report.csv"'

    writer = csv.writer(response)
    writer.writerow([
        'Title', 'Project', 'Assigned To', 'Status', 'Priority', 'Deadline'
    ])

    for task in Task.objects.select_related('project', 'assigned_to'):
        writer.writerow([
            task.title,
            task.project.name,
            task.assigned_to.username,
            task.status,
            task.priority,
            task.deadline
        ])

    return response


# ===================== EXCEL EXPORT =====================

@login_required
@manager_required
def export_tasks_excel(request):
    wb = Workbook()
    ws = wb.active
    ws.title = "Tasks Report"

    ws.append([
        'Title', 'Project', 'Assigned To', 'Status', 'Priority', 'Deadline'
    ])

    for task in Task.objects.select_related('project', 'assigned_to'):
        ws.append([
            task.title,
            task.project.name,
            task.assigned_to.username,
            task.status,
            task.priority,
            task.deadline.strftime('%Y-%m-%d')
        ])

    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = 'attachment; filename="tasks_report.xlsx"'

    wb.save(response)
    return response
