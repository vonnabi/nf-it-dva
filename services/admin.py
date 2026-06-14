from django.contrib import admin
from .models import Case, Service


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'price_from', 'order')
    prepopulated_fields = {'slug': ('title',)}


@admin.register(Case)
class CaseAdmin(admin.ModelAdmin):
    list_display = ('title', 'client', 'service', 'year')
    prepopulated_fields = {'slug': ('title',)}
