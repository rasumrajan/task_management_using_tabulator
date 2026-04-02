from django.urls import path
from . import views

urlpatterns = [
    path("tasks/", views.task_page),
    path("task-data/", views.task_data),
    path("save-task/", views.save_task, name="save_task"),
    path("update-task/", views.update_task),
    path("delete-task/", views.delete_task),
    #-----update from employee side---------
    path("update-task-status/", views.update_task_status),
]