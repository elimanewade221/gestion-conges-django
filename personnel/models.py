from django.db import models
from django.conf import settings


class Service(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name='Nom du service')

    class Meta:
        verbose_name = 'Service'
        ordering = ['name']

    def __str__(self):
        return self.name


class Employee(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='employee')
    poste = models.CharField(max_length=100, verbose_name='Poste')
    service = models.ForeignKey(Service, on_delete=models.SET_NULL, null=True, related_name='employees')
    hire_date = models.DateField(verbose_name='Date d\'embauche')
    leave_balance = models.PositiveIntegerField(default=25, verbose_name='Solde de congés (jours)')

    class Meta:
        verbose_name = 'Employé'
        verbose_name_plural = 'Employés'

    def __str__(self):
        return f"{self.user.profile.first_name} {self.user.profile.last_name} — {self.poste}"


class LeaveRequest(models.Model):
    STATUS_CHOICES = [
        ('pending', 'En attente'),
        ('approved', 'Approuvé'),
        ('rejected', 'Refusé'),
    ]
    LEAVE_TYPES = [
        ('annual', 'Congé annuel'),
        ('sick', 'Congé maladie'),
        ('unpaid', 'Congé sans solde'),
        ('other', 'Autre'),
    ]

    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='leave_requests')
    leave_type = models.CharField(max_length=20, choices=LEAVE_TYPES, default='annual', verbose_name='Type')
    start_date = models.DateField(verbose_name='Date de début')
    end_date = models.DateField(verbose_name='Date de fin')
    reason = models.TextField(blank=True, verbose_name='Motif')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending', verbose_name='Statut')
    validated_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='validated_leaves', verbose_name='Validé par'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Demande de congé'
        verbose_name_plural = 'Demandes de congé'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.employee} — {self.get_leave_type_display()} ({self.get_status_display()})"

    @property
    def duration(self):
        return (self.end_date - self.start_date).days + 1
