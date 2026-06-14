from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    class Role(models.TextChoices):
        ADMIN = 'admin', 'Адміністратор'
        EMPLOYEE = 'employee', 'Працівник'

    role = models.CharField('Роль', max_length=20, choices=Role.choices, default=Role.EMPLOYEE)
    position = models.CharField('Посада', max_length=100, blank=True)
    avatar = models.ImageField('Аватар', upload_to='avatars/', blank=True, null=True)

    @property
    def is_admin_role(self):
        return self.role == self.Role.ADMIN or self.is_superuser

    @property
    def display_name(self):
        return self.get_full_name() or self.username

    @property
    def initials(self):
        name = self.display_name
        parts = name.split()
        return (parts[0][0] + (parts[1][0] if len(parts) > 1 else '')).upper()

    class Meta:
        verbose_name = 'Користувач'
        verbose_name_plural = 'Користувачі'
