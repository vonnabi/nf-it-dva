from django.contrib import admin
from .models import ContactRequest, Phone, SiteSettings

admin.site.register(SiteSettings)
admin.site.register(Phone)


@admin.register(ContactRequest)
class ContactRequestAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'service', 'created_at', 'is_processed')
    list_filter = ('is_processed',)
