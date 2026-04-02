from django.urls import path

from dashboard.views import employee_dashboard

urlpatterns = [
    path("", employee_dashboard, name="employee_dashboard"),
]