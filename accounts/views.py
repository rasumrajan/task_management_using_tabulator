from django.shortcuts import render
from django.contrib.auth.models import User
from .models import Employee, Department
from django.http import JsonResponse
import json


# ================= PAGE =================

def employee_table(request):
    departments = Department.objects.all()
    return render(request, "accounts/employee_table.html", {
        "departments": departments
    })


def employee_list(request):
    return render(request, "accounts/employee_data.html")


def department_page(request):
    return render(request, "accounts/department.html")


# ================= DEPARTMENT =================

def department_data(request):
    departments = Department.objects.all()

    data = []
    for d in departments:
        data.append({
            "id": d.id,
            "name": d.name,
        })

    return JsonResponse(data, safe=False)


def save_department(request):
    if request.method == "POST":
        data = json.loads(request.body)

        for row in data:
            name = row.get("name", "").strip()

            #  prevent empty + duplicate
            if name and not row.get("id"):
                if not Department.objects.filter(name=name).exists():
                    Department.objects.create(name=name)

        return JsonResponse({"status": "saved"})


def update_department(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)

            dept = Department.objects.get(id=data["id"])
            name = data.get("name", "").strip()

            if name:
                dept.name = name
                dept.save()

            return JsonResponse({"status": "updated"})

        except Exception as e:
            return JsonResponse({"error": str(e)})


def delete_department(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)

            dept = Department.objects.get(id=data["id"])
            dept.delete()

            return JsonResponse({"status": "deleted"})

        except Exception as e:
            return JsonResponse({"error": str(e)})


# ================= EMPLOYEE =================

def save_employee(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)

            print("DATA RECEIVED:", data)

            saved = 0

            for row in data:
                username = (row.get("username") or "").strip()
                password = (row.get("password") or "").strip()
                email = row.get("email")
                emp_id = row.get("emp_id")
                full_name = row.get("full_name")
                dept_id = row.get("department")

                if not username or not password:
                    continue

                if User.objects.filter(username=username).exists():
                    continue

                #  SAFE department fetch
                dept = None
                if dept_id:
                    dept = Department.objects.filter(id=int(dept_id)).first()

                if not dept:
                    return JsonResponse({"error": "Invalid department selected"})

                user = User.objects.create_user(
                    username=username,
                    password=password,
                    email=email
                )

                Employee.objects.create(
                    user=user,
                    emp_id=emp_id,
                    full_name=full_name,
                    department=dept
                )

                saved += 1

            if saved == 0:
                return JsonResponse({"error": "No valid data received"})

            return JsonResponse({"status": "saved"})

        except Exception as e:
            print("ERROR:", e)
            return JsonResponse({"error": str(e)})

def update_employee(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)

            emp = Employee.objects.get(id=data["id"])

            emp.full_name = data.get("full_name", "")
            emp.user.email = data.get("email", "")

            #  update department if sent
            dept_id = data.get("department")
            if dept_id:
                emp.department = Department.objects.filter(id=dept_id).first()

            emp.user.save()
            emp.save()

            return JsonResponse({"status": "updated"})

        except Exception as e:
            return JsonResponse({"error": str(e)})


def delete_employee(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)

            emp = Employee.objects.get(id=data["id"])
            emp.user.delete()

            return JsonResponse({"status": "deleted"})

        except Exception as e:
            return JsonResponse({"error": str(e)})


def employee_data(request):
    employees = Employee.objects.select_related("user", "department")

    data = []
    for emp in employees:
        data.append({
            "id": emp.id,
            "emp_id": emp.emp_id or "",
            "full_name": emp.full_name or "",
            "email": emp.user.email or "",
            "department": emp.department.id if emp.department else "",
            "department_name": emp.department.name if emp.department else "",
        })

    return JsonResponse(data, safe=False)

#======Employee Performance Dashboard=========

def employee_performance(request):
    employees = Employee.objects.select_related("user", "department")

    data = []

    for emp in employees:
        data.append({
            "name": emp.full_name,
            "total": 0,
            "on_time": 0,
            "delayed": 0,
            "pending": 0,
            "score": 0,
        })

    return JsonResponse(data, safe=False)


def performance_page(request):
    return render(request, "accounts/performance.html")