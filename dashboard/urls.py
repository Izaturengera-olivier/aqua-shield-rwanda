from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    # Public
    path('', views.home, name='home'),
    path('flood-map/', views.flood_map, name='flood_map'),
    path('safe-water/', views.safe_water, name='safe_water'),
    path('reports/', views.reports, name='reports'),
    path('management/', views.management_dashboard, name='management_dashboard'),
    path('api/flood-zones/', views.api_flood_zones, name='api_flood_zones'),
    path('api/water-points/', views.api_water_points, name='api_water_points'),

    # Custom Admin — Auth
    path('admin-panel/login/', views.admin_login, name='admin_login'),
    path('admin-panel/logout/', views.admin_logout, name='admin_logout'),

    # Custom Admin — Home
    path('admin-panel/', views.admin_home, name='admin_home'),

    # Custom Admin — Flood Zones
    path('admin-panel/flood-zones/', views.admin_flood_zones, name='admin_flood_zones'),
    path('admin-panel/flood-zones/add/', views.admin_flood_zone_add, name='admin_flood_zone_add'),
    path('admin-panel/flood-zones/<int:pk>/edit/', views.admin_flood_zone_edit, name='admin_flood_zone_edit'),
    path('admin-panel/flood-zones/<int:pk>/delete/', views.admin_flood_zone_delete, name='admin_flood_zone_delete'),

    # Custom Admin — Water Points
    path('admin-panel/water-points/', views.admin_water_points, name='admin_water_points'),
    path('admin-panel/water-points/add/', views.admin_water_point_add, name='admin_water_point_add'),
    path('admin-panel/water-points/<int:pk>/edit/', views.admin_water_point_edit, name='admin_water_point_edit'),
    path('admin-panel/water-points/<int:pk>/delete/', views.admin_water_point_delete, name='admin_water_point_delete'),

    # Custom Admin — Alerts
    path('admin-panel/alerts/', views.admin_alerts, name='admin_alerts'),
    path('admin-panel/alerts/add/', views.admin_alert_add, name='admin_alert_add'),
    path('admin-panel/alerts/<int:pk>/edit/', views.admin_alert_edit, name='admin_alert_edit'),
    path('admin-panel/alerts/<int:pk>/delete/', views.admin_alert_delete, name='admin_alert_delete'),

    # Custom Admin — Reports
    path('admin-panel/reports/', views.admin_reports, name='admin_reports'),
    path('admin-panel/reports/<int:pk>/delete/', views.admin_report_delete, name='admin_report_delete'),
]
