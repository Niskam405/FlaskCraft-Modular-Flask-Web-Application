# Flask Industry-Standard Mini Project 🚀

A **clean, scalable Flask web application** built using **industry-standard architecture**.  
This project demonstrates how real-world Flask backends are structured using **App Factory, Blueprints, SQLAlchemy, Templates, and Static files**, along with **CRUD functionality**.

---

## 📌 Features

- App Factory pattern
- Modular Blueprints
- SQLAlchemy ORM integration
- CRUD operations (Create, Read, Update, Delete)
- HTML Templates with Jinja2
- Static assets (CSS)
- Service-layer architecture
- SQLite database (easy setup)
- Clean & scalable folder structure

---

## 🏗️ Project Structure

flask_app/
│
├── app/
│ ├── init.py # App factory
│ ├── config.py # App configuration
│ ├── extensions.py # SQLAlchemy initialization
│
│ ├── models/
│ │ └── user.py # Database model
│
│ ├── auth/
│ │ ├── routes.py # CRUD routes
│ │ └── services.py # Business logic
│
│ ├── main/
│ │ └── routes.py # Main routes
│
│ ├── utils/
│ │ └── decorators.py # Custom decorators (future use)
│
│ ├── templates/
│ │ ├── base.html
│ │ ├── login.html
│ │ ├── dashboard.html
│ │ └── users.html
│
│ └── static/
│ └── css/style.css
│
├── instance/
│ └── app.db # SQLite database
│
├── run.py # Application entry point
├── requirements.txt
└── README.md