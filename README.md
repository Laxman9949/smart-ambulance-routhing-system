# 🚑 ClearPath – Emergency Vehicle Management System

ClearPath is a web-based emergency response system designed to improve coordination between ambulance drivers and police control rooms. It enables real-time monitoring of emergency vehicles, helping reduce response time and improve decision-making during critical situations.

The system includes separate login interfaces for drivers and control room officers, along with role-based dashboards. Users are authenticated using Flask sessions, ensuring secure access to protected routes.

---

## 🔧 Tech Stack

- Frontend: HTML, CSS, JavaScript  
- Backend: Python (Flask)  
- Maps: Leaflet.js  
- Authentication: Flask Sessions  

---

## 📁 Project Structure


smart-ambulance/
│
├── app.py
├── routes/
│ ├── auth.py
│ └── dashboard.py
│
├── templates/
│ ├── driver-login.html
│ ├── control-login.html
│ ├── driver-dashboard.html
│ └── control-room.html
│
└── static/


---

## 🚀 Features

- Role-based login (Driver / Control Room)  
- Separate login pages for each role  
- Secure session-based authentication  
- Driver dashboard interface  
- Control room dashboard with live ambulance tracking  
- Interactive map with hospital markers  
- Protected backend routes  

---

## 🚀 Getting Started

### 1. Clone the repository


git clone https://github.com/your-username/clearpath.git

cd clearpath


### 2. Install dependencies


pip install flask


### 3. Run the application


python app.py


### 4. Open in browser


http://127.0.0.1:5000/
