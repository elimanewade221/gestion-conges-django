from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType


class Command(BaseCommand):
    help = 'Crée les rôles système (groupes) de l\'application'

    def handle(self, *args, **kwargs):
        roles = ['Employé', 'RH', 'Manager', 'Admin']

        for role_name in roles:
            group, created = Group.objects.get_or_create(name=role_name)
            if created:
                self.stdout.write(self.style.SUCCESS(f'Rôle "{role_name}" créé.'))
            else:
                self.stdout.write(f'Rôle "{role_name}" existe déjà.')

        self.stdout.write(self.style.SUCCESS('Rôles système configurés avec succès.'))
