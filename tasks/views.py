from datetime import datetime, timedelta
from django.shortcuts import render
from django.http import JsonResponse
import json
from .models import Task, TaskAssignment
from accounts.models import Employee
from django.utils import timezone
from django.contrib.auth.decorators import login_required


def task_page(request):
    employees = Employee.objects.all()
    return render(request, "tasks/task.html", {"employees": employees})


def task_data(request):

    assignments = TaskAssignment.objects.select_related("task", "employee")

    data = []

    for t in assignments:

        #  Expected Duration → hours
        if t.task.expected_duration:
            total_seconds = t.task.expected_duration.total_seconds()
            expected_hours = round(total_seconds / 3600, 2)
        else:
            expected_hours = 0

        data.append({
            "id": t.id,

            # TASK
            "title": t.task.title,
            "description": t.task.description,

            # EMPLOYEE
            "employee": t.employee.id,
            "emp_id": t.employee.emp_id,

            # DATES (CLEAN FORMAT)
            "assigned_date": t.assigned_date.strftime("%d-%m-%Y %H:%M"),
            "start_time": t.start_time.strftime("%d-%m-%Y %H:%M") if t.start_time else "",
            "deadline": t.deadline.strftime("%d-%m-%Y %H:%M") if t.deadline else "",
            "completed_time": t.completed_time.strftime("%d-%m-%Y %H:%M") if t.completed_time else "",

            # STATUS
            "status": t.status,

            # TIME
            "expected_duration": expected_hours,
            "actual_hours": t.actual_hours or 0,
        })

    return JsonResponse(data, safe=False)


def save_task(request):
    if request.method == "POST":

        data = json.loads(request.body)

        print("RECEIVED:", data)  # debug

        for row in data:

            if not row.get("title") or not row.get("employee"):
                continue

            #  CREATE / GET TASK
            task, created = Task.objects.get_or_create(
                title=row["title"],
                defaults={
                    "description": row.get("description", ""),
                    "expected_duration": timedelta(
                        hours=float(row.get("expected_hours", 0))
                    )
                }
            )

            #  EMPLOYEE
            try:
                emp = Employee.objects.get(id=int(row["employee"]))
            except:
                return JsonResponse({"error": "Invalid employee"})

            #  DEADLINE
            deadline = None
            if row.get("deadline"):
                try:
                    deadline = datetime.fromisoformat(
                        row["deadline"].replace("T", " ")
                    )
                except:
                    return JsonResponse({"error": "Invalid deadline format"})

            #  CREATE ASSIGNMENT
            TaskAssignment.objects.create(
                task=task,
                employee=emp,
                deadline=deadline,
                status=row.get("status", "pending")
            )

        return JsonResponse({"status": "saved"})


def update_task(request):
    if request.method == "POST":
        data = json.loads(request.body)

        t = Task.objects.get(id=data["id"])

        #  BASIC FIELDS
        t.title = data.get("title")
        t.description = data.get("description")
        t.status = data.get("status")

        #  DEADLINE FIX (IMPORTANT)
        if data.get("deadline"):
            try:
                t.deadline = datetime.fromisoformat(data["deadline"])
            except:
                pass

        #  EXPECTED HOURS
        t.expected_hours = data.get("expected_hours") or 0

        #  EMPLOYEE
        if data.get("employee"):
            t.employee = Employee.objects.get(id=int(data["employee"]))

        #  START TIME
        if t.status == "in_progress" and not t.start_time:
            t.start_time = datetime.now()

        #  COMPLETED TIME + ACTUAL HOURS
        if t.status == "completed":
            if not t.completed_time:
                t.completed_time = datetime.now()

            if t.start_time:
                duration = t.completed_time - t.start_time
                t.actual_hours = round(duration.total_seconds() / 3600, 2)

        t.save()

        return JsonResponse({"status": "updated"})

def delete_task(request):
    if request.method == "POST":
        data = json.loads(request.body)

        Task.objects.get(id=data["id"]).delete()

        return JsonResponse({"status": "deleted"})

@login_required
def update_task_status(request):

    data = json.loads(request.body)

    task = TaskAssignment.objects.get(id=data["id"])

    task.status = data["status"]

    if task.status == "in_progress" and not task.start_time:
        task.start_time = timezone.now()

    if task.status == "completed":
        task.completed_time = timezone.now()

        if task.start_time:
            diff = task.completed_time - task.start_time
            task.actual_hours = round(diff.total_seconds() / 3600, 2)

    task.save()

    return JsonResponse({"status": "updated"})


