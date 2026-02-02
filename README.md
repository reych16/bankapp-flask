# BankApp – Online Banking System (Flask)

BankApp is a modular online banking web application built with **Python and Flask**, designed to simulate core functionalities of a real-world digital banking platform.

This project focuses on **clean architecture**, **separation of concerns**, and **scalable backend design**, following best practices used in production-grade applications.

---

## Features

- User authentication (login / logout)
- Account opening and management
- Balance overview and transaction history
- Internal transfers between accounts
- Transfers to other users
- SINPE-style transfers via phone number
- Service payments
- Credit card request simulation
- Favorite accounts management
- Password change and recovery
- Transaction receipts (comprobantes)

> All data is currently handled **in-memory** to keep the focus on application logic and architecture.

---

## Architecture Overview

The application follows a **layered architecture** using **Flask Blueprints** and the **App Factory** pattern.

bank_app/
│
├── run.py # Application entry point
├── requirements.txt
│
├── bank_app/ # Main Python package
│ ├── __init__.py # App Factory
│ ├── config.py # Configuration
│ │
│ ├── models/ # Domain models
│ ├── services/ # Business logic
│ └── routes/ # Flask routes (Blueprints)
│
├── templates/ # HTML templates
└── static/ # CSS and static assets


---

## Tech Stack

- **Python 3**
- **Flask**
- HTML / CSS
- Jinja2 templates
- In-memory data structures (simulation)

---
## How to Run the Project

1. Clone the repository:
```bash
git clone <repository-url>
cd bank_app
```

2.Create and activate a virtual environment:
```bash
python -m venv venv
source venv/bin/activate   # macOS / Linux
```
3.Install dependencies:
```bash
pip install -r requirements.txt
```
4.Run the application:
```bash
python run.py
```
5. Open your browser:
```text
http://127.0.0.1:5000
```

## Design Decisions
- Modular structure using Flask Blueprints
- App Factory pattern for scalability
- Clear separation between routing, services, and models
- Business logic isolated from controllers
- Ready for database integration (SQLAlchemy, PostgreSQL, etc.)

## Future Improvements
- Database integration
- REST API layer
- Authentication hardening
- Automated tests
- Docker support
- Production-ready deployment (Gunicorn / uWSGI)

## Author
Developed by **Reychel Vargas**
Software Engineering student with a strong focus on backend development and scalable systems.
---
This project was built as an academic and portfolio project to demonstrate backend architecture, clean code practices, and system design skills.
