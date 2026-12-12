(() => {
  const form = document.getElementById('sos-form');
  if (!form) return;
  const status = document.getElementById('gps-status');
  const result = document.getElementById('sos-result');
  const latInput = document.getElementById('sos-lat');
  const lonInput = document.getElementById('sos-lon');
  const getLocationButton = document.getElementById('get-location');
  const submitButton = document.getElementById('send-sos');
  let coordinates = null;

  getLocationButton.addEventListener('click', () => {
    result.replaceChildren();
    if (!navigator.geolocation) {
      status.textContent = 'This browser does not support GPS location.';
      return;
    }
    status.textContent = 'Requesting your location permission…';
    navigator.geolocation.getCurrentPosition((position) => {
      coordinates = {latitude: position.coords.latitude, longitude: position.coords.longitude};
      latInput.value = coordinates.latitude;
      lonInput.value = coordinates.longitude;
      status.textContent = `GPS ready: ${coordinates.latitude.toFixed(5)}, ${coordinates.longitude.toFixed(5)}`;
      status.classList.add('gps-ready');
    }, (error) => {
      status.textContent = error.code === 1 ? 'Location permission denied. Allow location access and try again.' : 'Could not get GPS location. Try again in an open area.';
      status.classList.remove('gps-ready');
    }, {enableHighAccuracy: true, timeout: 15000, maximumAge: 0});
  });

  function getCurrentCoordinates() {
    return new Promise((resolve, reject) => {
      if (!navigator.geolocation) return reject(new Error('This browser does not support GPS location.'));
      navigator.geolocation.getCurrentPosition(
        (position) => resolve({latitude: position.coords.latitude, longitude: position.coords.longitude}),
        () => reject(new Error('Could not get GPS location. Allow location permission and try again.')),
        {enableHighAccuracy: true, timeout: 15000, maximumAge: 0}
      );
    });
  }

  form.addEventListener('submit', async (event) => {
    event.preventDefault();
    result.replaceChildren();
    const name = document.getElementById('sos-name').value.trim();
    const phone = document.getElementById('sos-phone').value.trim();
    const message = document.getElementById('sos-message').value.trim();
    if (!name || !phone) {
      result.innerHTML = '<div class="alert alert-warning">Please enter your name and phone number.</div>';
      return;
    }
    submitButton.disabled = true;
    submitButton.textContent = 'Getting GPS and sending…';
    try {
      // One-click flow: if the user has not previewed GPS, collect it now.
      if (!coordinates) {
        status.textContent = 'Getting your current GPS location…';
        coordinates = await getCurrentCoordinates();
        latInput.value = coordinates.latitude;
        lonInput.value = coordinates.longitude;
        status.textContent = `GPS ready: ${coordinates.latitude.toFixed(5)}, ${coordinates.longitude.toFixed(5)}`;
        status.classList.add('gps-ready');
      }
      const csrf = form.querySelector('input[name="csrfmiddlewaretoken"]')?.value || document.querySelector('meta[name="csrf-token"]')?.content || '';
      const response = await fetch(form.dataset.apiUrl, {
        method: 'POST',
        headers: {'Content-Type': 'application/json', 'X-CSRFToken': csrf},
        body: JSON.stringify({name, phone, message, ...coordinates})
      });
      const data = await response.json();
      if (!response.ok) throw new Error(data.message || data || 'Request failed');
      result.innerHTML = `<div class="alert alert-success"><strong>SOS request recorded.</strong><br>Reference number: #${Number(data.reference)}<br>${String(data.message || '')}</div>`;
      form.reset();
      coordinates = null;
      status.textContent = 'GPS location has not been collected yet.';
      status.classList.remove('gps-ready');
    } catch (error) {
      result.textContent = error.message || 'Could not send the SOS request. Please try again.';
      result.className = 'alert alert-danger mt-3';
    } finally {
      submitButton.disabled = false;
      submitButton.textContent = 'SEND SOS REQUEST';
    }
  });
})();
