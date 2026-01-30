from django.urls import path
from .views import employee_task_list, update_task_status, manager_task_list

urlpatterns = [
    path('employee/', employee_task_list, name='employee_tasks'),
    path('update/<int:task_id>/', update_task_status, name='update_task_status'),
    path('manager/', manager_task_list, name='manager_tasks'),
]
