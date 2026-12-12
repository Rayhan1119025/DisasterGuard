(() => {
  const button = document.getElementById('get-weather');
  const output = document.getElementById('weather-result');
  if (!button || !output) return;
  button.addEventListener('click', () => {
    if (!navigator.geolocation) {
      output.textContent = 'Your browser does not support location access.';
      return;
    }
    button.disabled = true;
    output.textContent = 'Getting your location…';
    navigator.geolocation.getCurrentPosition(async (position) => {
      try {
        const params = new URLSearchParams({lat: position.coords.latitude, lon: position.coords.longitude});
        const response = await fetch(`${window.DISASTERGUARD_WEATHER_API}?${params}`);
        const data = await response.json();
        if (!response.ok || !data.available) throw new Error(data.message || 'Weather data is unavailable.');
        output.textContent = `${data.location || 'Your area'}: ${data.temperature}°C, ${data.description}. Humidity ${data.humidity}%, wind ${data.wind_speed} m/s.`;
      } catch (error) {
        output.textContent = error.message || 'Could not load weather data.';
      } finally { button.disabled = false; }
    }, () => {
      output.textContent = 'Location permission denied or unavailable.';
      button.disabled = false;
    }, {enableHighAccuracy: false, timeout: 10000});
  });
})();
