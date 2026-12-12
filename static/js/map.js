(() => {
  const mapElement = document.getElementById('disaster-map');
  if (!mapElement || !window.L) return;

  const map = L.map('disaster-map').setView([23.6850, 90.3563], 7);
  
const CARTO_API_KEY = 'cb1_5p4v_1_e3cc84645a70c7b3c1137efc';

L.tileLayer(
  `https://basemaps.cartocdn.com/rastertiles/voyager/{z}/{x}/{y}{r}.png?key=${CARTO_API_KEY}`,
  {
    maxZoom: 20,
    maxNativeZoom: 18,
    attribution:
      '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors, ' +
      '&copy; <a href="https://carto.com/attributions/">CARTO</a>'
  }
).addTo(map);


  const layers = L.featureGroup().addTo(map);
  const colors = {low: '#0d6efd', medium: '#ffc107', high: '#fd7e14', critical: '#dc3545'};
  const safe = (value) => String(value ?? '').replace(/[&<>"']/g, (char) => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[char]));

  async function loadMapData() {
    try {
      const response = await fetch(window.DISASTERGUARD_MAP_API);
      if (!response.ok) throw new Error('Map data unavailable');
      const data = await response.json();
      layers.clearLayers();

      (data.risk_zones || []).forEach((zone) => {
        const circle = L.circle([zone.latitude, zone.longitude], {
          radius: Number(zone.radius_km) * 1000,
          color: colors[zone.severity] || colors.high,
          fillColor: colors[zone.severity] || colors.high,
          fillOpacity: 0.16,
          weight: 2
        });
        circle.bindPopup(`<strong>Risk zone: ${safe(zone.name)}</strong><br>${safe(zone.description)}<br>Severity: ${safe(zone.severity)}<br>Radius: ${safe(zone.radius_km)} km`);
        layers.addLayer(circle);
      });

      (data.alerts || []).forEach((alert) => {
        const marker = L.circleMarker([alert.latitude, alert.longitude], {
          radius: 9, color: '#fff', weight: 2,
          fillColor: colors[alert.severity] || colors.critical, fillOpacity: 1
        });
        marker.bindPopup(`<strong>${safe(alert.title)}</strong><br>${safe(alert.disaster_type)} · ${safe(alert.severity)}<br>${safe(alert.area)}`);
        layers.addLayer(marker);
      });

      (data.shelters || []).forEach((shelter) => {
        const marker = L.marker([shelter.latitude, shelter.longitude]);
        const directionUrl = `https://www.openstreetmap.org/directions?from=&to=${encodeURIComponent(shelter.latitude + ',' + shelter.longitude)}`;
        marker.bindPopup(`<strong>${safe(shelter.name)}</strong><br>${safe(shelter.address)}<br>Status: ${safe(shelter.status)}<br>Capacity: ${safe(shelter.current_occupancy)}/${safe(shelter.capacity)}<br><a target="_blank" rel="noopener" href="${directionUrl}">Get directions</a>`);
        layers.addLayer(marker);
      });

      if (layers.getLayers().length) map.fitBounds(layers.getBounds().pad(0.15), {maxZoom: 12});
    } catch (error) {
      const note = document.createElement('div');
      note.className = 'alert alert-warning mt-3';
      note.textContent = 'Map data could not be loaded. Please refresh the page.';
      mapElement.after(note);
    }
  }

  document.getElementById('locate-me')?.addEventListener('click', () => {
    if (!navigator.geolocation) return window.alert('Geolocation is not supported by this browser.');
    navigator.geolocation.getCurrentPosition((position) => {
      const point = [position.coords.latitude, position.coords.longitude];
      map.setView(point, 14);
      L.marker(point).addTo(map).bindPopup('Your current location').openPopup();
    }, () => window.alert('Location permission was not granted. Check your browser settings.'), {enableHighAccuracy: true, timeout: 10000});
  });

  loadMapData();
})();
