from django.urls import path
from .views import (
    dashboard,
    export_tasks_csv,
    export_tasks_excel
)

urlpatterns = [
    path('', dashboard, name='analytics_dashboard'),
    path('export/csv/', export_tasks_csv, name='export_tasks_csv'),
    path('export/excel/', export_tasks_excel, name='export_tasks_excel'),
]
