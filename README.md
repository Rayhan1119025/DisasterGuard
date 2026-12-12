# DisasterGuard — Smart Disaster Preparedness and Emergency Response Platform

A Django full-stack academic project based on the submitted Web Technologies Sessional proposal. It includes disaster alerts, a Leaflet/OpenStreetMap map, risk zones, safe shelters, browser GPS-based SOS logging, safety guides and a staff-only dashboard.

## 1. Technology stack

- Frontend: HTML5, CSS3, JavaScript, Bootstrap 5
- Backend: Python and Django 5.2
- Development database: SQLite
- Production database: PostgreSQL (via `DATABASE_URL`)
- Maps: Leaflet.js + OpenStreetMap
- Optional weather endpoint: OpenWeatherMap current-weather API
- Hosting target: Render or PythonAnywhere

The app stores latitude/longitude as numeric coordinates so the same project can run on SQLite locally and PostgreSQL in production. A full PostGIS/GeoDjango spatial-query upgrade can be added if the course specifically requires spatial database operations; the current map uses Leaflet and coordinate-based markers/circles.

## 2. Requirements

Install Python 3.11 or 3.12, VS Code and Git. Internet access is needed to install Python packages and load Bootstrap/Leaflet/OpenStreetMap tiles from their CDNs.

## 3. Run on Windows (VS Code)

Open VS Code → File → Open Folder → select the `DisasterGuard` folder. Open Terminal → New Terminal and run these commands one by one.

### Step A — Create a virtual environment

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run this once in the current terminal, then activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

### Step B — Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Step C — Create your environment file

```powershell
Copy-Item .env.example .env
```

Open `.env`. For local development, `DEBUG=True` is fine. Replace `SECRET_KEY` with a long random value before deployment. The weather API key is optional; without it, the weather widget displays a configuration message.

### Step D — Create database tables

```powershell
python manage.py makemigrations
python manage.py migrate
```

### Step E — Create the administrator account

```powershell
python manage.py createsuperuser
```

Enter a username, email (optional) and password. Remember these credentials; they are used to access the admin dashboard.

### Step F — Add demonstration data

```powershell
python manage.py seed_demo
```

The sample alert, risk zone, shelter and guides are demonstration records only. Their location/status is not official. Edit or remove them before presenting as real information.

### Step G — Start the website

```powershell
python manage.py runserver
```

Open this address in Chrome:

```text
http://127.0.0.1:8000/
```

Admin dashboard: log in with the superuser account at `/accounts/login/`. The Django admin is at `/admin/`.

## 4. First-time project walkthrough

1. Open the home page and review the latest alert cards.
2. Open **Alerts**. The page refreshes the alert feed every two seconds (best-effort browser polling; not a guaranteed emergency-grade delivery SLA).
3. Open **Risk Map**. It shows risk-zone circles, alert markers and shelter markers. Click a marker for details.
4. Open **Shelters**. Check capacity and open OpenStreetMap directions.
5. Open **Safety Guides**. Filter by disaster type; each guide is grouped by Before, During or After.
6. Open **Emergency SOS**. Enter a name and phone, allow browser GPS access, collect coordinates and submit. The request is saved in the database.
7. Log in as staff and open **Admin Dashboard**. Create alerts, shelters and risk zones; review SOS records and update their status.

## 5. OpenWeatherMap API (optional)

1. Create an account at OpenWeatherMap and obtain an API key.
2. Put the key in `.env`:

```text
OPENWEATHER_API_KEY=your_actual_api_key
```

3. Stop and restart the Django server. The home-page weather button will request the browser's location and show current weather data.

Weather data is not an official disaster warning feed. Real warning publication should be verified against government meteorological and disaster-management authorities.

## 6. Git and GitHub

```powershell
git init
git add .
git commit -m "Initial DisasterGuard Django project"
```

Create an empty repository on GitHub, then follow GitHub's instructions to add the remote and push. Do not upload `.env`, database files, passwords or API keys. `.gitignore` excludes them.

## 7. Production deployment checklist

- Set `DEBUG=False`.
- Set a strong `SECRET_KEY`.
- Set `ALLOWED_HOSTS` to the deployed hostname.
- Set `DATABASE_URL` to the PostgreSQL connection string.
- Set `OPENWEATHER_API_KEY` if using the weather feature.
- Run `python manage.py migrate` and `python manage.py collectstatic --noinput` during deployment.
- Create a production superuser with `python manage.py createsuperuser`.
- Configure HTTPS and verify `CSRF_TRUSTED_ORIGINS` if the hosting provider requires it.

A sample `render.yaml` is included. Review the provider's current deployment settings before publishing.

## 8. Tests

```powershell
python manage.py test
```

The included tests cover public home-page loading, alert JSON, map data and SOS database recording. Before final submission, also manually test account registration/login, staff permissions, mobile layout, GPS permission denial, invalid form data and API/network failure.

## 9. Important limitations and safety

- This is an academic demonstration, not an official emergency-response service.
- SOS records are stored in the project database only; they are not sent to police, ambulance, fire service or a government control room.
- Browser GPS requires user permission and a secure context (localhost is permitted for development; deployed sites should use HTTPS).
- Alert polling every two seconds is best-effort and does not guarantee delivery within two seconds under all network/server conditions.
- OpenStreetMap map tiles require internet access. Shelter directions open an external OpenStreetMap directions page.
- Sample data must never be presented as verified real-world shelter or hazard information.
- The included database fields are latitude/longitude numbers. PostGIS spatial indexes and advanced spatial queries are not configured in this starter implementation.

## 10. Suggested final report/demo sequence

1. Problem statement and project objective.
2. Three-tier architecture: Presentation, Application and Data tiers.
3. Technology stack and database models.
4. Public user workflow: alerts → map → shelters → guides → SOS.
5. Staff workflow: create alert/shelter/risk zone → review SOS.
6. Testing: Django tests, browser checks and a controlled load test (e.g. Locust) if required by the instructor.
7. Limitations, future improvements and conclusion.

## 11. Optional load test (up to 200 simulated visitors)

Install development-only packages:

```powershell
pip install -r requirements-dev.txt
```

Start the Django server in one terminal, then in a second terminal run:

```powershell
locust -f locustfile.py --host http://127.0.0.1:8000
```

Open `http://localhost:8089`, set **Number of users** to `200`, choose a gradual spawn rate such as `10` users/second, and start the test. Run load tests only against your own local or authorized deployment. A successful 200-user test must be measured and reported from Locust; the project does not claim the target is already achieved.
