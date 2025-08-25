CodeAlpha Task: Event Registration System
This is a Django-based backend for an Event Registration System, built as part of the CodeAlpha Internship tasks. The project provides a RESTful API to manage events and user registrations, with user authentication and an admin panel for organizers. The system allows users to view events, register for events, view their registrations, and cancel them, while organizers can manage events and registrations via the Django admin panel.
Features

View Events: List all available events (GET /api/events/).
Event Details: View details of a specific event (GET /api/events/<id>/).
Register for Events: Users can register for an event (POST /api/register/).
View Registrations: Authenticated users can view their registrations (GET /api/registrations/).
Cancel Registrations: Authenticated users can cancel their registrations (DELETE /api/registrations/<id>/).
User Authentication: Supports user signup and login using Django's authentication system.
Admin Panel: Organizers can manage events and registrations at /admin/.
Data Display: APIs return detailed data, including event titles in registrations (e.g., event_title).

Tech Stack

Backend: Django 4.2.7, Django REST Framework 3.14.0
Database: SQLite (default, can be switched to PostgreSQL for production)
Authentication: Django Authentication (Session-based)
Frontend: Basic HTML templates for home, login, and signup pages

Prerequisites

Python 3.8 or higher
Git
Virtual environment (recommended)
A web browser or API client (e.g., Postman) for testing APIs

Setup Instructions

Clone the Repository:
git clone https://github.com/diaamohammad/codealpa_task.git
cd event_system


Create and Activate a Virtual Environment:
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate


Install Dependencies:
pip install -r requirements.txt


Apply Database Migrations:
python manage.py migrate


Create a Superuser for the Admin Panel:
python manage.py createsuperuser


Run the Development Server:
python manage.py runserver


Access the Application:

APIs: http://localhost:8000/api/
Admin Panel: http://localhost:8000/admin/
Home Page: http://localhost:8000/
Login: http://localhost:8000/accounts/login/
Signup: http://localhost:8000/accounts/signup/



API Endpoints



Endpoint
Method
Description
Authentication



/api/events/
GET
List all events
None


/api/events/<id>/
GET
Get details of a specific event
None


/api/register/
POST
Register for an event
Required


/api/registrations/
GET
List authenticated user's registrations
Required


/api/registrations/<id>/
DELETE
Cancel a registration
Required


Example API Usage

List Events:
curl http://localhost:8000/api/events/

Response:
[
    {
        "id": 1,
        "title": "Django Workshop",
        "description": "A workshop on Django",
        "date": "2025-09-01T10:00:00Z",
        "location": "Cairo"
    }
]


Register for an Event:
curl -X POST http://localhost:8000/api/register/ \
-H "Content-Type: application/json" \
-H "Cookie: sessionid=your_session_id" \
-H "X-CSRFToken: your_csrf_token" \
-d '{"event": 1}'

Response:
{
    "id": 1,
    "user": 1,
    "user_username": "diaamohammad",
    "event": 1,
    "event_title": "Django Workshop",
    "registration_date": "2025-08-25T13:36:00Z"
}


List User Registrations:
curl http://localhost:8000/api/registrations/ \
-H "Cookie: sessionid=your_session_id"

Response:
[
    {
        "id": 1,
        "user": 1,
        "user_username": "diaamohammad",
        "event": 1,
        "event_title": "Django Workshop",
        "registration_date": "2025-08-25T13:36:00Z"
    }
]



Project Structure
event_system/
├── event_system/          # Django project settings
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── events/               # Django app for events and registrations
│   ├── __init__.py
│   ├── admin.py
│   ├── models.py
│   ├── serializers.py
│   ├── urls.py
│   └── views.py
├── templates/
   /            # HTML templates
│   ├── home.html
│   ├── login.html
│   └── signup.html
├── manage.py             # Django management script
├── .gitignore            # Git ignore file
├── requirements.txt       # Project dependencies
└── README.md             # This file

Notes

Database: The project uses SQLite by default. For production, consider switching to PostgreSQL by updating settings.py.
Security: Update SECRET_KEY and set DEBUG=False in production.
Authentication: APIs requiring authentication need a valid sessionid cookie, obtainable by logging in via /accounts/login/.
Admin Panel: Use the admin panel to add/edit events and registrations.

License
MIT License