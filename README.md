# 🛡️ Smart Web Vulnerability Scanner (SWAVS)

## 📌 Project Overview

Smart Web Vulnerability Scanner (SWAVS) is a Python-based web application designed to perform automated security assessments on web applications. It helps identify common security issues through passive analysis techniques such as website crawling, HTTP security header inspection, cookie analysis, and HTML form inspection. The application provides an interactive dashboard, stores scan history, and generates downloadable PDF reports.

This project was developed using **Flask**, **SQLite**, **Bootstrap**, **Chart.js**, and **ReportLab** to demonstrate practical web security concepts and secure software development.

---

# 🚀 Features

* 🔐 User Registration & Login Authentication
* 👤 User Session Management
* 🌐 Website Crawling
* 🛡️ HTTP Security Header Analysis
* 🍪 Cookie Security Analysis
* 📝 HTML Form Analysis
* ⚠️ Vulnerability Detection Engine
* 📊 Dashboard Analytics
* 📈 Interactive Charts (Pie & Bar)
* 📄 PDF Report Generation
* 📂 Reports Management
* 📜 Scan History
* 🔍 Search & Filter Functionality
* 💾 SQLite Database Storage
* 📱 Responsive Bootstrap Interface

---

# 🛠️ Technologies Used

## Backend

* Python 3.x
* Flask
* Flask-Login
* SQLAlchemy
* SQLite

## Frontend

* HTML5
* CSS3
* Bootstrap 5
* JavaScript
* Chart.js

## Security Libraries

* Requests
* BeautifulSoup4
* Validators

## Report Generation

* ReportLab

---

# 📂 Project Structure

```
Smart_Web_Vulnerability_Scanner/

│
├── app.py
├── config.py
├── requirements.txt
├── README.md
│
├── database/
│
├── models/
│   ├── user.py
│   ├── scan.py
│   └── vulnerability.py
│
├── routes/
│   ├── auth.py
│   ├── dashboard.py
│   └── scan.py
│
├── scanner/
│   ├── crawler.py
│   ├── headers.py
│   ├── cookies.py
│   ├── forms.py
│   ├── vulnerability_engine.py
│   └── report_generator.py
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── new_scan.html
│   ├── history.html
│   ├── reports.html
│   └── scan_result.html
│
├── reports/
├── logs/
└── screenshots/
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/Smart_Web_Vulnerability_Scanner.git

cd Smart_Web_Vulnerability_Scanner
```

---

## Create Virtual Environment

```bash
python3 -m venv venv
```

Activate the environment.

### Linux

```bash
source venv/bin/activate
```

### Windows

```bash
venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run the Application

```bash
python app.py
```

Open your browser:

```
http://127.0.0.1:5000
```

---

# 📊 Application Workflow

```
User Login
      │
      ▼
Dashboard
      │
      ▼
Start New Scan
      │
      ▼
Website Crawler
      │
      ▼
Header Analysis
      │
      ▼
Cookie Analysis
      │
      ▼
Form Analysis
      │
      ▼
Vulnerability Detection
      │
      ▼
Store Results
      │
      ▼
Dashboard Analytics
      │
      ▼
Generate PDF Report
```

---

# 📸 Screenshots

Add screenshots in the `screenshots/` folder.

Example:

* Login Page
* Dashboard
* New Scan
* Scan Result
* Reports
* History
* PDF Report

---

# 📊 Dashboard Features

* Total Scans
* Total Vulnerabilities
* Severity Statistics
* Latest Scan Information
* Pie Chart
* Bar Chart

---

# 📄 Reports

The application automatically generates downloadable PDF reports containing:

* Scan Target
* Scan Status
* Vulnerability Summary
* Severity Levels
* Recommendations

---

# 🔒 Vulnerability Checks

The scanner currently performs:

* Website Crawling
* HTTP Security Header Inspection
* Cookie Analysis
* HTML Form Analysis
* Basic Vulnerability Detection
* Severity Classification

---

# 📈 Future Enhancements

* XSS Payload Testing
* SQL Injection Detection
* CSRF Detection Improvements
* Authentication Testing
* Multi-threaded Scanning
* Email Notifications
* Scan Scheduling
* REST API
* Docker Deployment

---

# 🎯 Learning Outcomes

This project demonstrates knowledge of:

* Python Programming
* Flask Web Development
* Secure Coding Practices
* SQLAlchemy ORM
* SQLite Database Design
* Web Security Fundamentals
* OWASP Concepts
* PDF Report Generation
* Dashboard Development
* Data Visualization
* Git & GitHub Version Control

---

# 👨‍💻 Author

**Sabahat Fathima**

B.Tech Computer Science & Engineering

---

# 📜 License

This project is developed for educational and internship purposes.
