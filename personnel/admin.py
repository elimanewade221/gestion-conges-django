from django.contrib import admin
from .models import Service, Employee, LeaveRequest


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['name']


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['user', 'poste', 'service', 'hire_date', 'leave_balance']
    list_filter = ['service']


@admin.register(LeaveRequest)
class LeaveRequestAdmin(admin.ModelAdmin):
    list_display = ['employee', 'leave_type', 'start_date', 'end_date', 'status', 'validated_by']
    list_filter = ['status', 'leave_type']
