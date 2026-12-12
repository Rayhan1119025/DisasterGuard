from django import forms
from .models import Alert, RiskZone, Shelter

class BootstrapModelForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            existing = field.widget.attrs.get('class', '')
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs['class'] = (existing + ' form-check-input').strip()
            elif isinstance(field.widget, forms.Select):
                field.widget.attrs['class'] = (existing + ' form-select').strip()
            else:
                field.widget.attrs['class'] = (existing + ' form-control').strip()

class AlertForm(BootstrapModelForm):
    class Meta:
        model = Alert
        fields = ['title', 'disaster_type', 'severity', 'area', 'description', 'latitude', 'longitude', 'source', 'starts_at', 'ends_at', 'is_active']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'starts_at': forms.DateTimeInput(attrs={'type': 'datetime-local'}, format='%Y-%m-%dT%H:%M'),
            'ends_at': forms.DateTimeInput(attrs={'type': 'datetime-local'}, format='%Y-%m-%dT%H:%M'),
        }

class ShelterForm(BootstrapModelForm):
    class Meta:
        model = Shelter
        fields = ['name', 'address', 'district', 'latitude', 'longitude', 'capacity', 'current_occupancy', 'status', 'contact_number', 'facilities', 'is_active']
        widgets = {'facilities': forms.Textarea(attrs={'rows': 3})}

class RiskZoneForm(BootstrapModelForm):
    class Meta:
        model = RiskZone
        fields = ['name', 'description', 'severity', 'latitude', 'longitude', 'radius_km', 'is_active']
        widgets = {'description': forms.Textarea(attrs={'rows': 3})}
