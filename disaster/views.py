import json
import requests
from django.conf import settings
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.http import JsonResponse
from django.db.models import Q
from django.utils import timezone
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_GET, require_POST
from .forms import AlertForm, ShelterForm, RiskZoneForm
from .models import Alert, RiskZone, Shelter, SOSRequest, SafetyGuide


def current_alerts():
    now = timezone.now()
    return Alert.objects.filter(is_active=True, starts_at__lte=now).filter(Q(ends_at__isnull=True) | Q(ends_at__gte=now))


def home(request):
    context = {
        'latest_alerts': current_alerts()[:4],
        'shelter_count': Shelter.objects.filter(is_active=True).exclude(status='closed').count(),
        'active_alert_count': current_alerts().count(),
        'risk_zone_count': RiskZone.objects.filter(is_active=True).count(),
    }
    return render(request, 'disaster/home.html', context)


def alerts(request):
    alert_list = current_alerts()
    severity = request.GET.get('severity')
    if severity in dict(Alert.Severity.choices):
        alert_list = alert_list.filter(severity=severity)
    return render(request, 'disaster/alerts.html', {'alerts': alert_list, 'severities': Alert.Severity.choices, 'selected_severity': severity})


def map_page(request):
    return render(request, 'disaster/map.html')


def shelters(request):
    shelter_list = Shelter.objects.filter(is_active=True)
    status = request.GET.get('status')
    if status in dict(Shelter.Status.choices):
        shelter_list = shelter_list.filter(status=status)
    return render(request, 'disaster/shelters.html', {'shelters': shelter_list, 'statuses': Shelter.Status.choices, 'selected_status': status})


def sos_page(request):
    return render(request, 'disaster/sos.html')


def guides(request):
    guides_list = SafetyGuide.objects.filter(is_published=True)
    disaster_type = request.GET.get('type')
    if disaster_type in dict(Alert.DisasterType.choices):
        guides_list = guides_list.filter(disaster_type=disaster_type)
    return render(request, 'disaster/guides.html', {'guides': guides_list, 'disaster_types': Alert.DisasterType.choices, 'selected_type': disaster_type})


def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Your account has been created.')
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})


@staff_member_required
def dashboard(request):
    context = {
        'alert_count': Alert.objects.count(),
        'shelter_count': Shelter.objects.count(),
        'riskzone_count': RiskZone.objects.count(),
        'new_sos_count': SOSRequest.objects.filter(status=SOSRequest.Status.NEW).count(),
        'recent_sos': SOSRequest.objects.all()[:8],
        'recent_alerts': Alert.objects.all()[:6],
        'recent_shelters': Shelter.objects.all()[:6],
        'sos_status_choices': SOSRequest.Status.choices,
    }
    return render(request, 'disaster/dashboard.html', context)


@staff_member_required
def alert_create(request):
    form = AlertForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Disaster alert created successfully.')
        return redirect('dashboard')
    return render(request, 'disaster/object_form.html', {'form': form, 'heading': 'Create disaster alert'})


@staff_member_required
def alert_edit(request, pk):
    obj = get_object_or_404(Alert, pk=pk)
    form = AlertForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        messages.success(request, 'Alert updated successfully.')
        return redirect('dashboard')
    return render(request, 'disaster/object_form.html', {'form': form, 'heading': 'Edit disaster alert'})


@staff_member_required
def shelter_create(request):
    form = ShelterForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Shelter added successfully.')
        return redirect('dashboard')
    return render(request, 'disaster/object_form.html', {'form': form, 'heading': 'Add safe shelter'})


@staff_member_required
def shelter_edit(request, pk):
    obj = get_object_or_404(Shelter, pk=pk)
    form = ShelterForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        messages.success(request, 'Shelter updated successfully.')
        return redirect('dashboard')
    return render(request, 'disaster/object_form.html', {'form': form, 'heading': 'Edit safe shelter'})


@staff_member_required
def riskzone_create(request):
    form = RiskZoneForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Risk zone added successfully.')
        return redirect('dashboard')
    return render(request, 'disaster/object_form.html', {'form': form, 'heading': 'Add risk zone'})


@staff_member_required
@require_POST
def sos_update_status(request, pk):
    sos = get_object_or_404(SOSRequest, pk=pk)
    status = request.POST.get('status')
    if status in dict(SOSRequest.Status.choices):
        sos.status = status
        sos.save(update_fields=['status'])
        messages.success(request, 'SOS status updated.')
    return redirect('dashboard')


@require_GET
def api_alerts(request):
    items = current_alerts().values('id', 'title', 'disaster_type', 'severity', 'area', 'description', 'created_at')[:30]
    data = list(items)
    for item in data:
        item['created_at'] = item['created_at'].isoformat()
    return JsonResponse({'alerts': data})


@require_GET
def api_map_data(request):
    alerts_data = list(current_alerts().filter(latitude__isnull=False, longitude__isnull=False).values('id', 'title', 'disaster_type', 'severity', 'area', 'latitude', 'longitude'))
    risk_data = list(RiskZone.objects.filter(is_active=True).values('id', 'name', 'description', 'severity', 'latitude', 'longitude', 'radius_km'))
    shelter_data = list(Shelter.objects.filter(is_active=True).values('id', 'name', 'address', 'district', 'latitude', 'longitude', 'status', 'capacity', 'current_occupancy', 'contact_number'))
    return JsonResponse({'alerts': alerts_data, 'risk_zones': risk_data, 'shelters': shelter_data})


@require_POST
def api_create_sos(request):
    try:
        payload = json.loads(request.body.decode('utf-8'))
        name = str(payload.get('name', '')).strip()
        phone = str(payload.get('phone', '')).strip()
        message = str(payload.get('message', '')).strip()
        latitude = float(payload.get('latitude'))
        longitude = float(payload.get('longitude'))
    except (ValueError, TypeError, json.JSONDecodeError):
        return JsonResponse({'success': False, 'message': 'Invalid SOS information or GPS coordinates.'}, status=400)
    if not name or not phone or not (-90 <= latitude <= 90) or not (-180 <= longitude <= 180):
        return JsonResponse({'success': False, 'message': 'Name, phone and valid GPS coordinates are required.'}, status=400)
    sos = SOSRequest.objects.create(
        user=request.user if request.user.is_authenticated else None,
        name=name, phone=phone, message=message, latitude=latitude, longitude=longitude,
    )
    return JsonResponse({'success': True, 'message': 'SOS request recorded for the project demo.', 'reference': sos.pk}, status=201)


@require_GET
def api_weather(request):
    if not settings.OPENWEATHER_API_KEY:
        return JsonResponse({'available': False, 'message': 'OpenWeatherMap API key is not configured.'}, status=503)
    try:
        lat = float(request.GET.get('lat'))
        lon = float(request.GET.get('lon'))
        response = requests.get(
            'https://api.openweathermap.org/data/2.5/weather',
            params={'lat': lat, 'lon': lon, 'appid': settings.OPENWEATHER_API_KEY, 'units': 'metric'},
            timeout=8,
        )
        response.raise_for_status()
        payload = response.json()
        return JsonResponse({'available': True, 'location': payload.get('name'), 'temperature': payload.get('main', {}).get('temp'), 'description': payload.get('weather', [{}])[0].get('description'), 'humidity': payload.get('main', {}).get('humidity'), 'wind_speed': payload.get('wind', {}).get('speed')})
    except (ValueError, TypeError):
        return JsonResponse({'available': False, 'message': 'Valid latitude and longitude are required.'}, status=400)
    except requests.RequestException:
        return JsonResponse({'available': False, 'message': 'Weather service is temporarily unavailable.'}, status=502)
