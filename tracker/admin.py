from django.contrib import admin

from .models import Application


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('role', 'company', 'status', 'date_applied', 'updated_at')
    list_filter = ('status',)
    search_fields = ('company', 'role', 'notes')
