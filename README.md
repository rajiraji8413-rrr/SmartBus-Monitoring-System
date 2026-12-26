# 🚌 SmartBus Monitoring System

A Django-based web application designed to provide bus route information, passenger crowd monitoring, simulated bus tracking, and administrative reporting.

## 📌 Project Overview

SmartBus Monitoring System helps passengers view bus routes, search for buses between stops, monitor passenger occupancy, and receive high-crowd alerts.

Administrators can manage bus information, routes, bus stops, update passenger counts, and download PDF and Excel reports.

## ✨ Features

### 👤 Passenger Module
- Passenger Registration and Login
- Passenger Dashboard
- Search Bus by Source and Destination
- View Bus and Route Information
- View Ordered Bus Stops
- Live Passenger Count Refresh
- Crowd Level Monitoring
- High Crowd Notification

### 🚌 Bus Monitoring
- Bus Details and Capacity
- Passenger Occupancy Percentage
- Low, Medium and High Crowd Classification
- Rule-Based Crowd Estimation
- Interactive Map using Leaflet
- Simulated Bus Movement

### 🔐 Admin Module
- Admin Dashboard
- Manage Buses, Routes and Bus Stops
- Update Passenger Count
- View Bus and Route Statistics
- Crowd Analysis Charts
- Download PDF Reports
- Download Excel Reports

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| MySQL | Database |
| HTML5 | Frontend structure |
| CSS3 | Styling |
| JavaScript | Dynamic functionality |
| Bootstrap | UI components |
| Leaflet.js | Interactive maps |
| Chart.js | Dashboard charts |
| ReportLab | PDF reports |
| OpenPyXL | Excel reports |

## 📂 Project Structure

```text
SmartBus-Monitoring-System/
│
├── accounts/
├── buses/
├── bus_routes/
├── crowd_ai/
├── crowd_detection/
├── passengers/
├── tracking/
├── smartbus_backend/
├── templates/
├── static/
├── manage.py
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/rajiraji8413-rrr/SmartBus-Monitoring-System.git
```

### 2. Open the Project Folder

```bash
cd SmartBus-Monitoring-System
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Required Packages

Install the dependencies used by the project:

```bash
pip install Django mysqlclient reportlab openpyxl
```

Install any additional packages required by your environment.

### 6. Configure MySQL Database

Create a MySQL database:

```sql
CREATE DATABASE smartbus_db;
```

Configure your database credentials and Django secret key using environment variables or your local settings.

### 7. Apply Migrations

```bash
python manage.py migrate
```

### 8. Create Administrator Account

```bash
python manage.py createsuperuser
```

### 9. Run the Development Server

```bash
python manage.py runserver
```

Open your browser:

```text
http://127.0.0.1:8000/
```

## 🔗 Application URLs

| Page | URL |
|---|---|
| Passenger Registration | `/register/` |
| Passenger Login | `/login/` |
| Passenger Dashboard | `/dashboard/` |
| Live Bus Data API | `/api/live-data/` |
| Django Admin | `/admin/` |
| Admin Dashboard | `/admin-dashboard/` |

## 📊 Crowd Monitoring Logic

The system calculates passenger occupancy using:

```text
Occupancy Percentage =
(Current Passengers / Bus Capacity) × 100
```

Crowd classification:

| Occupancy | Crowd Level |
|---|---|
| 0–40% | Low |
| Above 40–75% | Medium |
| Above 75% | High |

The current crowd estimation is a rule-based demonstration, not a trained machine-learning model.

## 🗺️ Map and Tracking

The application uses Leaflet.js to display bus stops and route information on an interactive map.

**Note:** Bus movement is simulated in the browser. Actual GPS-based vehicle tracking is not currently integrated.

## 📄 Reports

Administrators can download:
- PDF Bus Report
- Excel Bus Report

Reports include bus information, route details, passenger counts, capacity and crowd statistics.

## 🚀 Future Enhancements

- Real-Time GPS Integration
- Automated Passenger Counting
- Machine Learning-Based Crowd Prediction
- Estimated Arrival Time using Live Vehicle Data
- Mobile Application
- Multi-Route Journey Planning
- Push Notifications

## 👩‍💻 Developer

**Project:** SmartBus Monitoring System

**GitHub Repository:**  
https://github.com/rajiraji8413-rrr/SmartBus-Monitoring-System

---

⭐ If you find this project useful, consider giving the repository a star.