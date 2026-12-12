# DisasterGuard — একদম শুরু থেকে চালানোর বাংলা গাইড

এই ফাইলটি নতুনদের জন্য। প্রথমে শুধু লোকাল কম্পিউটারে ওয়েবসাইটটি চালু করো। সব ঠিকমতো চলার পর GitHub ও hosting-এ যাবে।

## ১. কী কী ইনস্টল করতে হবে?

1. **Python 3.12** — Django চালানোর জন্য। ইনস্টল করার সময় `Add Python to PATH` টিক দেবে।
2. **Visual Studio Code (VS Code)** — কোড লেখার জন্য।
3. **Google Chrome** — ওয়েবসাইট পরীক্ষা করার জন্য।
4. **Git** — পরে GitHub-এ কোড আপলোড করার জন্য।

এই Django project চালাতে XAMPP লাগবে না। Django-এর নিজস্ব development server আছে এবং শুরুতে SQLite database ব্যবহার হবে।

## ২. Project folder খোলা

1. `DisasterGuard.zip` extract করো।
2. Extract করা `DisasterGuard` folder-টি VS Code দিয়ে খোলো: **File → Open Folder**।
3. VS Code-এ **Terminal → New Terminal** নির্বাচন করো।
4. Terminal-এ নিশ্চিত হও যে বর্তমান path `DisasterGuard` folder-এর ভেতরে।

## ৩. Virtual Environment তৈরি

Terminal-এ একবারে একটি করে command চালাও:

```powershell
py -3.12 -m venv .venv
```

এরপর activate করো:

```powershell
.venv\Scripts\Activate.ps1
```

যদি script execution error আসে:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

সফল হলে terminal-এর শুরুতে `(.venv)` দেখাবে।

## ৪. Django ও প্রয়োজনীয় package install

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Install শেষ না হওয়া পর্যন্ত terminal বন্ধ করবে না।

## ৫. Environment file তৈরি

```powershell
Copy-Item .env.example .env
```

VS Code Explorer থেকে `.env` ফাইল খোলো। Local development-এর জন্য আপাতত `DEBUG=True` থাকবে। `OPENWEATHER_API_KEY` ফাঁকা রাখতে পারো। পরে OpenWeatherMap API key পেলে বসাবে।

## ৬. Database তৈরি

```powershell
python manage.py makemigrations
python manage.py migrate
```

এতে SQLite database এবং প্রয়োজনীয় table তৈরি হবে। Project-এর model-গুলো `disaster/models.py` ফাইলে আছে।

## ৭. Admin account তৈরি

```powershell
python manage.py createsuperuser
```

Username, email (optional), password দাও। Password লেখার সময় terminal-এ অক্ষর দেখা নাও যেতে পারে—এটাই স্বাভাবিক।

## ৮. Demo data যোগ

```powershell
python manage.py seed_demo
```

এতে sample alert, sample risk zone, sample shelter এবং safety guide তৈরি হবে। এগুলো শুধু project demonstration-এর জন্য; বাস্তব সরকারি তথ্য নয়।

## ৯. Website চালু

```powershell
python manage.py runserver
```

Chrome-এ যাও:

```text
http://127.0.0.1:8000/
```

Server বন্ধ করতে terminal-এ `Ctrl + C` চাপবে। আবার চালু করতে `python manage.py runserver` লিখবে।

## ১০. Website-এর কোন page কী কাজ করে?

| URL | কাজ |
|---|---|
| `/` | Home page এবং overview |
| `/alerts/` | Disaster alert feed; প্রতি ২ সেকেন্ডে refresh চেষ্টা করে |
| `/map/` | Leaflet map: alert, risk zone, shelter |
| `/shelters/` | Shelter list, capacity, directions |
| `/guides/` | Before, During, After safety guide |
| `/sos/` | GPS নিয়ে SOS request database-এ save |
| `/accounts/signup/` | সাধারণ user registration |
| `/accounts/login/` | Login |
| `/dashboard/` | Staff/admin dashboard |
| `/admin/` | Django built-in admin panel |

## ১১. Admin dashboard কীভাবে ব্যবহার করবে?

1. `/accounts/login/`-এ গিয়ে `createsuperuser` দিয়ে বানানো account দিয়ে login করো।
2. `/dashboard/` খোলো।
3. `Create alert` দিয়ে নতুন alert তৈরি করো।
4. `Add shelter` দিয়ে shelter-এর নাম, address, latitude, longitude, capacity দাও।
5. `Add risk zone` দিয়ে map-এ দেখানোর জন্য centre latitude/longitude এবং radius দাও।
6. `/sos/` page থেকে একটি test SOS পাঠাও।
7. আবার `/dashboard/`-এ গিয়ে SOS record এবং status update পরীক্ষা করো।

## ১২. Latitude ও Longitude কোথা থেকে পাবে?

Google Maps-এ কোনো জায়গায় right-click করলে coordinates দেখা যায়। Latitude এবং longitude আলাদা করে form-এ বসাবে। ভুল coordinate দিলে map-এ ভুল জায়গা দেখাবে। Sample shelter-এর coordinate-কে বাস্তব shelter location হিসেবে ব্যবহার করবে না।

## ১৩. SOS পরীক্ষা

1. `/sos/` page খোলো।
2. নাম ও ফোন নম্বর লিখো।
3. `Get my current GPS location` চাপো।
4. Chrome location permission চাইলে Allow দাও।
5. GPS coordinate দেখা গেলে `SEND SOS REQUEST` চাপো।
6. Admin dashboard-এ গিয়ে SOS record দেখো।

মনে রাখবে: এই project SOS database-এ save করে; বাস্তবে police, ambulance বা fire service-এ message পাঠায় না। Real emergency হলে official emergency service-এ যোগাযোগ করতে হবে।

## ১৪. Common error এবং সমাধান

- **`python is not recognized`**: Python PATH-এ যোগ হয়নি। Python installer আবার চালিয়ে Add Python to PATH নির্বাচন করো।
- **`No module named django`**: virtual environment activate করে `pip install -r requirements.txt` চালাও।
- **`can't open file manage.py`**: terminal সঠিক `DisasterGuard` folder-এ নেই। VS Code-এ সঠিক folder open করো।
- **`port 8000 already in use`**: `python manage.py runserver 8001` চালিয়ে `http://127.0.0.1:8001/` খোলো।
- **Map blank**: Internet connection পরীক্ষা করো; OpenStreetMap tiles online থেকে load হয়।
- **GPS কাজ করছে না**: browser permission Allow করো। Localhost-এ GPS সাধারণত চলে; deployed website-এ HTTPS লাগবে।
- **Admin dashboard access denied**: সাধারণ user নয়, `createsuperuser` account দিয়ে login করো।

## ১৫. পরের ধাপ

প্রথমে local website চালু করে প্রতিটি page পরীক্ষা করো। তারপর database, form, map, SOS এবং admin dashboard বুঝে নাও। সব ঠিক হলে GitHub-এ push, Render-এ deploy, test report এবং presentation প্রস্তুত করবে।
