from django import forms
from .models import LeaveRequest, Employee, Service


class LeaveRequestForm(forms.ModelForm):
    class Meta:
        model = LeaveRequest
        fields = ['leave_type', 'start_date', 'end_date', 'reason']
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'end_date': forms.DateInput(attrs={'type': 'date'}),
            'reason': forms.Textarea(attrs={'rows': 3}),
        }
        labels = {
            'leave_type': 'Type de congé',
            'start_date': 'Date de début',
            'end_date': 'Date de fin',
            'reason': 'Motif',
        }

    def clean(self):
        cleaned_data = super().clean()
        start = cleaned_data.get('start_date')
        end = cleaned_data.get('end_date')
        if start and end and end < start:
            raise forms.ValidationError('La date de fin doit être après la date de début.')
        return cleaned_data


class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ['poste', 'service', 'hire_date', 'leave_balance']
        widgets = {
            'hire_date': forms.DateInput(attrs={'type': 'date'}),
        }
        labels = {
            'poste': 'Poste',
            'service': 'Service',
            'hire_date': 'Date d\'embauche',
            'leave_balance': 'Solde de congés',
        }


class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = ['name']
        labels = {'name': 'Nom du service'}
