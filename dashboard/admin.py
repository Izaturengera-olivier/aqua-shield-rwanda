from django.contrib import admin
from .models import FloodZone, WaterPoint, CommunityReport, EmergencyAlert


@admin.register(FloodZone)
class FloodZoneAdmin(admin.ModelAdmin):
    list_display = ('name', 'risk_level')
    list_filter = ('risk_level',)
    search_fields = ('name',)


@admin.register(WaterPoint)
class WaterPointAdmin(admin.ModelAdmin):
    list_display = ('name', 'status', 'latitude', 'longitude')
    list_filter = ('status',)
    search_fields = ('name',)


@admin.register(CommunityReport)
class CommunityReportAdmin(admin.ModelAdmin):
    list_display = ('report_type', 'location', 'created_at')
    list_filter = ('report_type',)
    ordering = ('-created_at',)


@admin.register(EmergencyAlert)
class EmergencyAlertAdmin(admin.ModelAdmin):
    list_display = ('message', 'active', 'created_at')
    list_filter = ('active',)
    ordering = ('-created_at',)
