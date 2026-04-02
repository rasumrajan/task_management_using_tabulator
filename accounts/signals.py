# accounts/signals.py

from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Employee, Department


@receiver(post_save, sender=User)
def create_employee(sender, instance, created, **kwargs):
    if created:
        dept = Department.objects.first()  # default department

        Employee.objects.create(
            user=instance,
            full_name=instance.username,
            department=dept
        )