from django.contrib import admin
from .models import Task
from .models import Task, ActivityLog


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'project', 'assigned_to', 'status', 'priority', 'deadline')
    list_filter = ('status', 'priority', 'project')
    search_fields = ('title',)


@admin.register(ActivityLog)
class ActivityLogAdmin(admin.ModelAdmin):
    list_display = ('user', 'task', 'old_status', 'new_status', 'timestamp')
    list_filter = ('old_status', 'new_status')
