from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (('NEV-IT', {'fields': ('role', 'position', 'avatar')}),)
    list_display = ('username', 'email', 'first_name', 'last_name', 'role', 'position')
    list_filter = ('role',)
