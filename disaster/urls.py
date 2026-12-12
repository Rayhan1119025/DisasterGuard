from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('alerts/', views.alerts, name='alerts'),
    path('map/', views.map_page, name='map'),
    path('shelters/', views.shelters, name='shelters'),
    path('sos/', views.sos_page, name='sos'),
    path('guides/', views.guides, name='guides'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('dashboard/alerts/add/', views.alert_create, name='alert_create'),
    path('dashboard/alerts/<int:pk>/edit/', views.alert_edit, name='alert_edit'),
    path('dashboard/shelters/add/', views.shelter_create, name='shelter_create'),
    path('dashboard/shelters/<int:pk>/edit/', views.shelter_edit, name='shelter_edit'),
    path('dashboard/risk-zones/add/', views.riskzone_create, name='riskzone_create'),
    path('dashboard/sos/<int:pk>/status/', views.sos_update_status, name='sos_update_status'),
    path('api/alerts/', views.api_alerts, name='api_alerts'),
    path('api/map-data/', views.api_map_data, name='api_map_data'),
    path('api/sos/', views.api_create_sos, name='api_create_sos'),
    path('api/weather/', views.api_weather, name='api_weather'),
]
