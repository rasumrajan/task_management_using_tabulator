from django.urls import path

from accounts import views

urlpatterns = [
    path('employee-list/', views.employee_list, name='employee_list'),
    path('employee-table/', views.employee_table, name='employee_table'),
    path('employee-data/', views.employee_data, name='employee_data'),
    path('save-employee/', views.save_employee, name='save_employee'),
    path('update-employee/', views.update_employee),
    path('delete-employee/', views.delete_employee),
    #------department-----------
    path('departments/', views.department_page,name='departments'),
    path('department-data/', views.department_data),
    path('save-department/', views.save_department),
    path('update-department/', views.update_department),
    path('delete-department/', views.delete_department),
    #-------Employee Performance------
    path("performance/", views.performance_page),
    path("performance-data/", views.employee_performance),
    #----------Login-------------------
    path("login/", views.employee_login, name="login"),
    path("logout/", views.employee_logout, name="logout"),
]