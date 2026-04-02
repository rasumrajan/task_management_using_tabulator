from django.contrib.auth.decorators import login_required
from accounts.models import Employee
from tasks.models import TaskAssignment
from django.shortcuts import render

# Create your views here.
@login_required
def employee_dashboard(request):

    employee = Employee.objects.get(user=request.user)

    tasks = TaskAssignment.objects.select_related("task").filter(
        employee=employee
    ).order_by("-assigned_date")

    return render(request, "dashboard/employee_dashboard.html", {
        "tasks": tasks,
        "employee": employee
    })