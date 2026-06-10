import json
from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import FloodZone, WaterPoint, CommunityReport, EmergencyAlert


# ──────────────────────────────────────────
#  PUBLIC VIEWS
# ──────────────────────────────────────────

def home(request):
    alerts = EmergencyAlert.objects.filter(active=True).order_by('-created_at')[:5]
    flood_zones = FloodZone.objects.all()
    water_points = WaterPoint.objects.all()
    total_reports = CommunityReport.objects.count()
    context = {
        'alerts': alerts,
        'flood_zones': flood_zones,
        'water_points': water_points,
        'total_reports': total_reports,
        'high_risk_count': FloodZone.objects.filter(risk_level='High').count(),
        'safe_water_count': WaterPoint.objects.filter(status='Safe').count(),
    }
    return render(request, 'dashboard/home.html', context)


def flood_map(request):
    flood_zones = list(FloodZone.objects.values())
    water_points = list(WaterPoint.objects.values())
    reports = list(CommunityReport.objects.values('id', 'report_type', 'location', 'latitude', 'longitude', 'notes'))
    context = {
        'flood_zones_json': json.dumps(flood_zones),
        'water_points_json': json.dumps(water_points),
        'reports_json': json.dumps(reports),
        'flood_zones': FloodZone.objects.all(),
    }
    return render(request, 'dashboard/flood_map.html', context)


def safe_water(request):
    water_points = WaterPoint.objects.all()
    context = {
        'water_points': water_points,
        'water_points_json': json.dumps(list(water_points.values())),
        'safe_count': water_points.filter(status='Safe').count(),
        'unsafe_count': water_points.filter(status='Unsafe').count(),
        'atrisk_count': water_points.filter(status='At risk').count(),
    }
    return render(request, 'dashboard/safe_water.html', context)


def reports(request):
    if request.method == 'POST':
        CommunityReport.objects.create(
            report_type=request.POST.get('report_type'),
            location=request.POST.get('location'),
            latitude=float(request.POST.get('latitude', -1.9441)),
            longitude=float(request.POST.get('longitude', 30.0619)),
            notes=request.POST.get('notes', ''),
        )
        return redirect('dashboard:reports')

    all_reports = CommunityReport.objects.order_by('-created_at')
    summary = {
        'flood': all_reports.filter(report_type='Flood').count(),
        'drainage': all_reports.filter(report_type='Blocked drainage').count(),
        'contamination': all_reports.filter(report_type='Water contamination').count(),
    }
    context = {
        'reports': all_reports[:20],
        'summary': summary,
        'reports_json': json.dumps(list(all_reports.values('id', 'report_type', 'location', 'latitude', 'longitude', 'notes'))),
    }
    return render(request, 'dashboard/reports.html', context)


def management_dashboard(request):
    all_reports = CommunityReport.objects.order_by('-created_at')
    context = {
        'zones': FloodZone.objects.count(),
        'high_zones': FloodZone.objects.filter(risk_level='High').count(),
        'safe_points': WaterPoint.objects.filter(status='Safe').count(),
        'unsafe_points': WaterPoint.objects.filter(status='Unsafe').count(),
        'atrisk_points': WaterPoint.objects.filter(status='At risk').count(),
        'active_alerts': EmergencyAlert.objects.filter(active=True).count(),
        'total_reports': all_reports.count(),
        'recent_reports': all_reports[:5],
        'alerts': EmergencyAlert.objects.order_by('-created_at')[:5],
        'flood_zones': FloodZone.objects.all(),
    }
    return render(request, 'dashboard/management.html', context)


def api_flood_zones(request):
    return JsonResponse(list(FloodZone.objects.values()), safe=False)


def api_water_points(request):
    return JsonResponse(list(WaterPoint.objects.values()), safe=False)


# ──────────────────────────────────────────
#  CUSTOM ADMIN — AUTH
# ──────────────────────────────────────────

def admin_login(request):
    if request.user.is_authenticated and request.user.is_staff:
        return redirect('dashboard:admin_home')
    if request.method == 'POST':
        user = authenticate(
            request,
            username=request.POST.get('username'),
            password=request.POST.get('password'),
        )
        if user and user.is_staff:
            login(request, user)
            return redirect('dashboard:admin_home')
        messages.error(request, 'Invalid credentials or insufficient permissions.')
    return render(request, 'dashboard/admin/login.html')


def admin_logout(request):
    logout(request)
    return redirect('dashboard:admin_login')


# ──────────────────────────────────────────
#  CUSTOM ADMIN — PROTECTED VIEWS
# ──────────────────────────────────────────

@login_required(login_url='dashboard:admin_login')
def admin_home(request):
    context = {
        'zones': FloodZone.objects.count(),
        'high_zones': FloodZone.objects.filter(risk_level='High').count(),
        'safe_points': WaterPoint.objects.filter(status='Safe').count(),
        'unsafe_points': WaterPoint.objects.filter(status='Unsafe').count(),
        'atrisk_points': WaterPoint.objects.filter(status='At risk').count(),
        'active_alerts': EmergencyAlert.objects.filter(active=True).count(),
        'total_alerts': EmergencyAlert.objects.count(),
        'total_reports': CommunityReport.objects.count(),
        'recent_reports': CommunityReport.objects.order_by('-created_at')[:5],
        'recent_alerts': EmergencyAlert.objects.order_by('-created_at')[:5],
    }
    return render(request, 'dashboard/admin/home.html', context)


# ── FLOOD ZONES ──

@login_required(login_url='dashboard:admin_login')
def admin_flood_zones(request):
    zones = FloodZone.objects.all()
    return render(request, 'dashboard/admin/flood_zones.html', {'zones': zones})


@login_required(login_url='dashboard:admin_login')
def admin_flood_zone_add(request):
    if request.method == 'POST':
        FloodZone.objects.create(
            name=request.POST.get('name'),
            description=request.POST.get('description', ''),
            risk_level=request.POST.get('risk_level'),
            coordinates=json.loads(request.POST.get('coordinates', '[]')),
        )
        messages.success(request, 'Flood zone added successfully.')
        return redirect('dashboard:admin_flood_zones')
    return render(request, 'dashboard/admin/flood_zone_form.html', {'action': 'Add'})


@login_required(login_url='dashboard:admin_login')
def admin_flood_zone_edit(request, pk):
    zone = get_object_or_404(FloodZone, pk=pk)
    if request.method == 'POST':
        zone.name = request.POST.get('name')
        zone.description = request.POST.get('description', '')
        zone.risk_level = request.POST.get('risk_level')
        zone.coordinates = json.loads(request.POST.get('coordinates', '[]'))
        zone.save()
        messages.success(request, 'Flood zone updated.')
        return redirect('dashboard:admin_flood_zones')
    return render(request, 'dashboard/admin/flood_zone_form.html', {'action': 'Edit', 'zone': zone})


@login_required(login_url='dashboard:admin_login')
def admin_flood_zone_delete(request, pk):
    zone = get_object_or_404(FloodZone, pk=pk)
    if request.method == 'POST':
        zone.delete()
        messages.success(request, 'Flood zone deleted.')
        return redirect('dashboard:admin_flood_zones')
    return render(request, 'dashboard/admin/confirm_delete.html', {'object': zone, 'type': 'Flood Zone'})


# ── WATER POINTS ──

@login_required(login_url='dashboard:admin_login')
def admin_water_points(request):
    points = WaterPoint.objects.all()
    return render(request, 'dashboard/admin/water_points.html', {'points': points})


@login_required(login_url='dashboard:admin_login')
def admin_water_point_add(request):
    if request.method == 'POST':
        WaterPoint.objects.create(
            name=request.POST.get('name'),
            status=request.POST.get('status'),
            latitude=float(request.POST.get('latitude')),
            longitude=float(request.POST.get('longitude')),
            description=request.POST.get('description', ''),
        )
        messages.success(request, 'Water point added.')
        return redirect('dashboard:admin_water_points')
    return render(request, 'dashboard/admin/water_point_form.html', {'action': 'Add'})


@login_required(login_url='dashboard:admin_login')
def admin_water_point_edit(request, pk):
    point = get_object_or_404(WaterPoint, pk=pk)
    if request.method == 'POST':
        point.name = request.POST.get('name')
        point.status = request.POST.get('status')
        point.latitude = float(request.POST.get('latitude'))
        point.longitude = float(request.POST.get('longitude'))
        point.description = request.POST.get('description', '')
        point.save()
        messages.success(request, 'Water point updated.')
        return redirect('dashboard:admin_water_points')
    return render(request, 'dashboard/admin/water_point_form.html', {'action': 'Edit', 'point': point})


@login_required(login_url='dashboard:admin_login')
def admin_water_point_delete(request, pk):
    point = get_object_or_404(WaterPoint, pk=pk)
    if request.method == 'POST':
        point.delete()
        messages.success(request, 'Water point deleted.')
        return redirect('dashboard:admin_water_points')
    return render(request, 'dashboard/admin/confirm_delete.html', {'object': point, 'type': 'Water Point'})


# ── ALERTS ──

@login_required(login_url='dashboard:admin_login')
def admin_alerts(request):
    alerts = EmergencyAlert.objects.order_by('-created_at')
    return render(request, 'dashboard/admin/alerts.html', {'alerts': alerts})


@login_required(login_url='dashboard:admin_login')
def admin_alert_add(request):
    if request.method == 'POST':
        EmergencyAlert.objects.create(
            message=request.POST.get('message'),
            active=request.POST.get('active') == 'on',
        )
        messages.success(request, 'Alert created.')
        return redirect('dashboard:admin_alerts')
    return render(request, 'dashboard/admin/alert_form.html', {'action': 'Add'})


@login_required(login_url='dashboard:admin_login')
def admin_alert_edit(request, pk):
    alert = get_object_or_404(EmergencyAlert, pk=pk)
    if request.method == 'POST':
        alert.message = request.POST.get('message')
        alert.active = request.POST.get('active') == 'on'
        alert.save()
        messages.success(request, 'Alert updated.')
        return redirect('dashboard:admin_alerts')
    return render(request, 'dashboard/admin/alert_form.html', {'action': 'Edit', 'alert': alert})


@login_required(login_url='dashboard:admin_login')
def admin_alert_delete(request, pk):
    alert = get_object_or_404(EmergencyAlert, pk=pk)
    if request.method == 'POST':
        alert.delete()
        messages.success(request, 'Alert deleted.')
        return redirect('dashboard:admin_alerts')
    return render(request, 'dashboard/admin/confirm_delete.html', {'object': alert, 'type': 'Alert'})


# ── REPORTS ──

@login_required(login_url='dashboard:admin_login')
def admin_reports(request):
    all_reports = CommunityReport.objects.order_by('-created_at')
    return render(request, 'dashboard/admin/reports.html', {'reports': all_reports})


@login_required(login_url='dashboard:admin_login')
def admin_report_delete(request, pk):
    report = get_object_or_404(CommunityReport, pk=pk)
    if request.method == 'POST':
        report.delete()
        messages.success(request, 'Report deleted.')
        return redirect('dashboard:admin_reports')
    return render(request, 'dashboard/admin/confirm_delete.html', {'object': report, 'type': 'Community Report'})
