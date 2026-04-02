from django.db import models
from accounts.models import Employee


# ======================
# TASK (TEMPLATE)
# ======================
class Task(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)

    #  Supports hours + days
    expected_duration = models.DurationField(null=True, blank=True)

    def __str__(self):
        return self.title


# ======================
# TASK ASSIGNMENT (REAL WORK)
# ======================
class TaskAssignment(models.Model):

    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("in_progress", "In Progress"),
        ("completed", "Completed"),
    ]

    task = models.ForeignKey(Task, on_delete=models.CASCADE)
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)

    assigned_date = models.DateTimeField(auto_now_add=True)

    # ⏱ tracking
    start_time = models.DateTimeField(null=True, blank=True)
    deadline = models.DateTimeField()

    completed_time = models.DateTimeField(null=True, blank=True)

    # ⏱ actual work duration (in hours)
    actual_hours = models.FloatField(null=True, blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="pending"
    )

    def __str__(self):
        return f"{self.task.title} - {self.employee.full_name}"