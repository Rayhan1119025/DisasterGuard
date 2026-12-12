(() => {
  const container = document.getElementById('alert-list');
  const status = document.getElementById('alert-refresh-status');
  if (!container || !window.DISASTERGUARD_ALERTS_API) return;

  const severityFilter = new URLSearchParams(window.location.search).get('severity') || '';
  const seenIds = new Set();
  let firstLoad = true;
  const notificationButton = document.getElementById('enable-alert-notifications');
  notificationButton?.addEventListener('click', async () => {
    if (!("Notification" in window)) { if (status) status.textContent = 'Browser notifications are not supported.'; return; }
    const permission = await Notification.requestPermission();
    if (status) status.textContent = permission === 'granted' ? 'Browser notifications enabled.' : 'Browser notifications were not enabled.';
  });
  const escapeText = (value) => String(value ?? '');

  function createAlertCard(alert) {
    const column = document.createElement('div');
    column.className = 'col-md-6';
    const article = document.createElement('article');
    article.className = 'card alert-card h-100';
    const body = document.createElement('div');
    body.className = 'card-body';
    const top = document.createElement('div');
    top.className = 'd-flex justify-content-between';
    const badge = document.createElement('span');
    badge.className = `severity severity-${escapeText(alert.severity)}`;
    badge.textContent = escapeText(alert.severity).toUpperCase();
    const date = document.createElement('span');
    date.className = 'small text-muted';
    date.textContent = new Date(alert.created_at).toLocaleString();
    top.append(badge, date);
    const title = document.createElement('h4');
    title.className = 'mt-3';
    title.textContent = escapeText(alert.title);
    const meta = document.createElement('div');
    meta.className = 'small text-muted mb-2';
    meta.textContent = `${escapeText(alert.disaster_type)} · ${escapeText(alert.area)}`;
    const description = document.createElement('p');
    description.textContent = escapeText(alert.description);
    body.append(top, title, meta, description);
    article.append(body);
    column.append(article);
    return column;
  }

  async function refreshAlerts() {
    try {
      const response = await fetch(window.DISASTERGUARD_ALERTS_API, {headers: {'X-Requested-With': 'XMLHttpRequest'}});
      if (!response.ok) throw new Error('Could not refresh alerts');
      const payload = await response.json();
      const allAlerts = payload.alerts || [];
      allAlerts.forEach((item) => {
        if (!firstLoad && !seenIds.has(item.id) && 'Notification' in window && Notification.permission === 'granted') {
          new Notification(item.title, {body: `${item.severity.toUpperCase()} · ${item.area}`});
        }
        seenIds.add(item.id);
      });
      firstLoad = false;
      const alerts = allAlerts.filter((item) => !severityFilter || item.severity === severityFilter);
      container.replaceChildren();
      if (!alerts.length) {
        const empty = document.createElement('div');
        empty.className = 'col-12';
        empty.innerHTML = '<div class="empty-state">There are currently no active alerts.</div>';
        container.append(empty);
      } else {
        alerts.forEach((item) => container.append(createAlertCard(item)));
      }
      if (status) status.textContent = `Last refreshed: ${new Date().toLocaleTimeString()} · every 2 seconds`;
    } catch (error) {
      if (status) status.textContent = 'Auto-refresh temporarily unavailable';
    }
  }

  refreshAlerts();
  window.setInterval(refreshAlerts, 2000);
})();
