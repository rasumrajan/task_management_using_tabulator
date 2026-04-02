from django.contrib import admin
from .models import Task, TaskAssignment


# ======================
# TASK ADMIN (TEMPLATE)
# ======================
@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ("title", "expected_duration")
    search_fields = ("title",)


# ======================
# TASK ASSIGNMENT ADMIN
# ======================
@admin.register(TaskAssignment)
class TaskAssignmentAdmin(admin.ModelAdmin):
    list_display = (
        "task",
        "employee_name",
        "employee_id",
        "status",
        "deadline",
        "start_time",
        "completed_time",
        "actual_hours",
    )

    list_filter = ("status", "deadline")

    search_fields = (
        "task__title",
        "employee__full_name",
        "employee__emp_id",
    )

    #  SHOW NAME
    def employee_name(self, obj):
        return obj.employee.full_name

    #  SHOW EMP ID
    def employee_id(self, obj):
        return obj.employee.emp_id