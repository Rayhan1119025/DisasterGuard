from django.core.management.base import BaseCommand
from django.utils import timezone
from disaster.models import Alert, RiskZone, Shelter, SafetyGuide

class Command(BaseCommand):
    help = 'Add sample DisasterGuard alerts, risk zones, shelters and safety guides.'

    def handle(self, *args, **options):
        if not Alert.objects.exists():
            Alert.objects.create(title='Demo Flood Warning', disaster_type='flood', severity='high', area='Cumilla Sadar, Bangladesh', description='Demonstration alert only. Verify all real warnings with official authorities.', latitude=23.4607, longitude=91.1809, source='DisasterGuard demo', starts_at=timezone.now())
        if not RiskZone.objects.exists():
            RiskZone.objects.create(name='Demo Risk Zone - Cumilla', description='Sample map circle for demonstration. Not an official risk boundary.', severity='high', latitude=23.4607, longitude=91.1809, radius_km=4)
        if not Shelter.objects.exists():
            Shelter.objects.create(name='Demo Community Shelter', address='Cumilla, Bangladesh (sample location)', district='Cumilla', latitude=23.4650, longitude=91.1750, capacity=300, current_occupancy=45, status='available', contact_number='00000000000', facilities='Drinking water, first aid (sample data)')
        if not SafetyGuide.objects.exists():
            examples = [
                ('flood', 'before', 'Prepare an emergency kit', 'Keep drinking water, dry food, essential medicines, a torch, batteries and important documents in a waterproof bag.'),
                ('flood', 'during', 'Move to higher ground', 'Follow official evacuation instructions. Avoid walking or driving through floodwater. Switch off electricity if it is safe to do so.'),
                ('flood', 'after', 'Return only when authorities say it is safe', 'Avoid damaged buildings and floodwater. Use safe drinking water and seek medical care for injuries or illness.'),
                ('cyclone', 'before', 'Prepare for a cyclone', 'Monitor official forecasts, identify the nearest official shelter and prepare essential supplies.'),
                ('cyclone', 'during', 'Stay inside or in an official shelter', 'Stay away from windows and coastal areas. Do not go outside during the eye of the storm.'),
                ('cyclone', 'after', 'Watch for hazards after the cyclone', 'Avoid fallen power lines, damaged structures and contaminated water. Follow local authority instructions.'),
                ('earthquake', 'before', 'Secure heavy furniture', 'Identify safe spots and practise Drop, Cover and Hold On with household members.'),
                ('earthquake', 'during', 'Drop, Cover and Hold On', 'Drop to your hands and knees, cover your head and neck, and hold on to sturdy cover.'),
                ('earthquake', 'after', 'Check for injuries and hazards', 'Move carefully, expect aftershocks and leave damaged buildings when safe.'),
            ]
            for disaster_type, phase, title, content in examples:
                SafetyGuide.objects.create(disaster_type=disaster_type, phase=phase, title=title, content=content)
        self.stdout.write(self.style.SUCCESS('Demo data is ready. Review all sample locations and messages before presenting.'))
