from django.contrib import admin
from .models import Team


@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = ['name', 'short_name', 'country', 'is_nottingham_forest', 'created_at']
    list_filter = ['country', 'is_nottingham_forest']
    search_fields = ['name', 'short_name', 'city']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'short_name', 'logo_url', 'api_id')
        }),
        ('Details', {
            'fields': ('founded_year', 'venue_name', 'venue_capacity', 'city', 'country')
        }),
        ('Flags', {
            'fields': ('is_nottingham_forest',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )