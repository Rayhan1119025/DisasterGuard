from django.contrib import admin
from .models import Alert, RiskZone, Shelter, SOSRequest, SafetyGuide

@admin.register(Alert)
class AlertAdmin(admin.ModelAdmin):
    list_display = ('title', 'disaster_type', 'severity', 'area', 'is_active', 'created_at')
    list_filter = ('disaster_type', 'severity', 'is_active')
    search_fields = ('title', 'area', 'description')

@admin.register(RiskZone)
class RiskZoneAdmin(admin.ModelAdmin):
    list_display = ('name', 'severity', 'latitude', 'longitude', 'radius_km', 'is_active')
    list_filter = ('severity', 'is_active')
    search_fields = ('name', 'description')

@admin.register(Shelter)
class ShelterAdmin(admin.ModelAdmin):
    list_display = ('name', 'district', 'status', 'capacity', 'current_occupancy', 'is_active')
    list_filter = ('status', 'district', 'is_active')
    search_fields = ('name', 'address', 'district')

@admin.register(SOSRequest)
class SOSRequestAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('name', 'phone', 'message')
    readonly_fields = ('user', 'name', 'phone', 'message', 'latitude', 'longitude', 'created_at')

@admin.register(SafetyGuide)
class SafetyGuideAdmin(admin.ModelAdmin):
    list_display = ('title', 'disaster_type', 'phase', 'is_published', 'display_order')
    list_filter = ('disaster_type', 'phase', 'is_published')
    search_fields = ('title', 'content')
