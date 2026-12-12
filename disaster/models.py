from django.conf import settings
from django.db import models
from django.utils import timezone


class Alert(models.Model):
    class Severity(models.TextChoices):
        LOW = 'low', 'Low'
        MEDIUM = 'medium', 'Medium'
        HIGH = 'high', 'High'
        CRITICAL = 'critical', 'Critical'

    class DisasterType(models.TextChoices):
        FLOOD = 'flood', 'Flood'
        CYCLONE = 'cyclone', 'Cyclone'
        EARTHQUAKE = 'earthquake', 'Earthquake'
        LANDSLIDE = 'landslide', 'Landslide'
        FIRE = 'fire', 'Fire'
        OTHER = 'other', 'Other'

    title = models.CharField(max_length=180)
    disaster_type = models.CharField(max_length=20, choices=DisasterType.choices, default=DisasterType.OTHER)
    severity = models.CharField(max_length=10, choices=Severity.choices, default=Severity.MEDIUM)
    area = models.CharField(max_length=180)
    description = models.TextField()
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    source = models.CharField(max_length=180, blank=True, help_text='Example: Admin notice, official bulletin')
    starts_at = models.DateTimeField(default=timezone.now)
    ends_at = models.DateTimeField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.title} ({self.get_severity_display()})'

    @property
    def is_current(self):
        now = timezone.now()
        return self.is_active and self.starts_at <= now and (self.ends_at is None or self.ends_at >= now)


class RiskZone(models.Model):
    name = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    severity = models.CharField(max_length=10, choices=Alert.Severity.choices, default=Alert.Severity.HIGH)
    latitude = models.FloatField(help_text='Decimal latitude, e.g. 23.4607')
    longitude = models.FloatField(help_text='Decimal longitude, e.g. 91.1809')
    radius_km = models.PositiveIntegerField(default=5, help_text='Approximate radius displayed on the map')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


class Shelter(models.Model):
    class Status(models.TextChoices):
        AVAILABLE = 'available', 'Available'
        LIMITED = 'limited', 'Limited Capacity'
        FULL = 'full', 'Full'
        CLOSED = 'closed', 'Closed'

    name = models.CharField(max_length=180)
    address = models.CharField(max_length=255)
    district = models.CharField(max_length=100, blank=True)
    latitude = models.FloatField()
    longitude = models.FloatField()
    capacity = models.PositiveIntegerField(default=100)
    current_occupancy = models.PositiveIntegerField(default=0)
    status = models.CharField(max_length=12, choices=Status.choices, default=Status.AVAILABLE)
    contact_number = models.CharField(max_length=30, blank=True)
    facilities = models.TextField(blank=True, help_text='Example: Drinking water, first aid, accessible toilet')
    is_active = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name

    @property
    def remaining_capacity(self):
        return max(self.capacity - self.current_occupancy, 0)


class SOSRequest(models.Model):
    class Status(models.TextChoices):
        NEW = 'new', 'New'
        RESPONDING = 'responding', 'Responding'
        RESOLVED = 'resolved', 'Resolved'

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='sos_requests')
    name = models.CharField(max_length=120)
    phone = models.CharField(max_length=30)
    message = models.TextField(blank=True)
    latitude = models.FloatField()
    longitude = models.FloatField()
    status = models.CharField(max_length=12, choices=Status.choices, default=Status.NEW)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'SOS from {self.name} - {self.created_at:%Y-%m-%d %H:%M}'


class SafetyGuide(models.Model):
    class Phase(models.TextChoices):
        BEFORE = 'before', 'Before'
        DURING = 'during', 'During'
        AFTER = 'after', 'After'

    disaster_type = models.CharField(max_length=20, choices=Alert.DisasterType.choices, default=Alert.DisasterType.OTHER)
    phase = models.CharField(max_length=10, choices=Phase.choices)
    title = models.CharField(max_length=180)
    content = models.TextField()
    display_order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ['disaster_type', 'phase', 'display_order', 'title']

    def __str__(self):
        return f'{self.get_disaster_type_display()} - {self.get_phase_display()}: {self.title}'
