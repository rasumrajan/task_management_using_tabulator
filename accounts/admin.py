from django.contrib import admin

from accounts.models import Department, Employee

# Register your models here.
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('emp_id', 'full_name', 'user', 'department')
admin.site.register(Employee)
admin.site.register(Department)