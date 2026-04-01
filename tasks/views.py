from django.shortcuts import render
from django.http import JsonResponse
import json
from .models import Task
from accounts.models import Employee


def task_page(request):
    employees = Employee.objects.all()
    return render(request, "tasks/task.html", {"employees": employees})


def task_data(request):
    tasks = Task.objects.select_related("employee")

    data = []
    for t in tasks:
        data.append({
            "id": t.id,
            "title": t.title,
            "employee": t.employee.id,
            "employee_name": t.employee.full_name,
            "start_date": str(t.start_date),
            "deadline": str(t.deadline),
            "status": t.status,
            "score": t.score,
        })

    return JsonResponse(data, safe=False)


def save_task(request):
    if request.method == "POST":
        data = json.loads(request.body)

        for row in data:
            if row.get("title") and row.get("employee"):

                emp = Employee.objects.filter(id=int(row["employee"])).first()

                Task.objects.create(
                    title=row["title"],
                    employee=emp,
                    start_date=row.get("start_date"),
                    deadline=row.get("deadline"),
                    status=row.get("status", "pending"),
                    score=row.get("score", 0)
                )

        return JsonResponse({"status": "saved"})


def update_task(request):
    if request.method == "POST":
        data = json.loads(request.body)

        t = Task.objects.get(id=data["id"])

        t.title = data.get("title")
        t.start_date = data.get("start_date")
        t.deadline = data.get("deadline")
        t.status = data.get("status")
        t.score = data.get("score")

        if data.get("employee"):
            t.employee = Employee.objects.get(id=int(data["employee"]))

        t.save()

        return JsonResponse({"status": "updated"})


def delete_task(request):
    if request.method == "POST":
        data = json.loads(request.body)

        Task.objects.get(id=data["id"]).delete()

        return JsonResponse({"status": "deleted"})



