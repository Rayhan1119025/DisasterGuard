import json
from django.test import TestCase
from django.urls import reverse
from .models import Alert, Shelter, SOSRequest

class PublicPagesTests(TestCase):
    def test_home_page_loads(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'DisasterGuard')

    def test_alert_api_returns_alerts(self):
        Alert.objects.create(title='Test flood alert', disaster_type='flood', severity='high', area='Cumilla', description='Test warning')
        response = self.client.get(reverse('api_alerts'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['alerts'][0]['title'], 'Test flood alert')

    def test_map_api_returns_all_map_layers(self):
        Shelter.objects.create(name='Test shelter', address='Cumilla', latitude=23.4, longitude=91.1)
        response = self.client.get(reverse('api_map_data'))
        self.assertEqual(response.status_code, 200)
        self.assertIn('risk_zones', response.json())
        self.assertEqual(len(response.json()['shelters']), 1)

    def test_sos_api_records_coordinates(self):
        payload = {'name': 'Test Person', 'phone': '01700000000', 'message': 'Need help', 'latitude': 23.4, 'longitude': 91.1}
        response = self.client.post(reverse('api_create_sos'), data=json.dumps(payload), content_type='application/json')
        self.assertEqual(response.status_code, 201)
        self.assertEqual(SOSRequest.objects.count(), 1)
        self.assertEqual(response.json()['success'], True)
