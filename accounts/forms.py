from django import forms
from django.contrib.auth.forms import UserCreationForm, PasswordChangeForm
from .models import CustomUser, UserProfile


class RegisterForm(UserCreationForm):
    first_name = forms.CharField(max_length=100, label='Prénom')
    last_name = forms.CharField(max_length=100, label='Nom')
    address = forms.CharField(widget=forms.Textarea(attrs={'rows': 2}), required=False, label='Adresse')
    birth_date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}), label='Date de naissance')

    class Meta:
        model = CustomUser
        fields = ['email', 'username', 'password1', 'password2']
        labels = {'email': 'Email', 'username': 'Nom d\'utilisateur'}

    def save(self, commit=True):
        user = super().save(commit=commit)
        if commit:
            UserProfile.objects.create(
                user=user,
                first_name=self.cleaned_data['first_name'],
                last_name=self.cleaned_data['last_name'],
                address=self.cleaned_data.get('address', ''),
                birth_date=self.cleaned_data['birth_date'],
            )
        return user


class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['first_name', 'last_name', 'address', 'photo']
        labels = {
            'first_name': 'Prénom',
            'last_name': 'Nom',
            'address': 'Adresse',
            'photo': 'Photo de profil',
        }
