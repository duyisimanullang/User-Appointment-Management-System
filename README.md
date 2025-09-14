# User Appointment Management System

[![Django](https://img.shields.io/badge/Django-5.2.6-green.svg)](https://djangoproject.com/)
[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-13+-blue.svg)](https://postgresql.org/)

## 📋 Overview

This is a user-friendly Django web application for managing appointments with timezone conflict handling and session-based authentication. The system allows users to create, view, and manage appointments while respecting the preferred timezones of participants.

## ✨ Features

- Simple Authentication: Login using only username with automatic user creation
- Session Management: Secure session-based authentication with 1-hour expiry
- User Profiles: Manage user information including preferred timezone
- Appointment Scheduling: Create and view appointments with participant invitations
- Timezone Handling: Automatic timezone conversion and working hours validation (08:00 - 17:00)
- Responsive UI: Minimalistic design with Bootstrap CSS framework
- API Endpoints: RESTful API for user data access

## 🛠️ Tech Stack

- Backend: Django 5.2.6
- Database: PostgreSQL
- Frontend: HTML5, CSS3, Bootstrap 5, JavaScript
- Authentication: Django Sessions
- Timezone: pytz library

## Prerequisites

- Python 3.8 or higher
- PostgreSQL database
- Git

## 🚀Installation & Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd appointment_system
```

### 2. Create Virtual Environment

```bash
# Windows
python -m venv env
env\Scripts\activate

# Linux/Mac
python -m venv env
source env/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
DB_NAME=appointment_db
DB_USER=your_db_user
DB_PASSWORD=your_db_password
DB_HOST=localhost
DB_PORT=5432
```

**Note**: Replace the database credentials with your actual PostgreSQL database information.

### 5. Setup Database

Create a PostgreSQL database:

```sql
CREATE DATABASE appointment_db;
```

Apply Django migrations:

```bash
python manage.py migrate
```

#### PostgreSQL Connection

The application connects to PostgreSQL using environment variables defined in the `.env` file. Django's ORM handles the database connection automatically. The connection settings in `settings.py` use `psycopg2-binary` as the database adapter. All datetime values are stored in UTC timezone, and the application uses PostgreSQL's native timezone support for efficient querying and data integrity.

To view the important tables in the PostgreSQL database, you can use the following SQL commands:

```sql
-- List all tables in the current database schema
\dt

-- Describe the users table
\d users_user

-- Describe the appointments table
\d appointments_appointment

-- Describe the appointment participants join table
\d appointments_appointment_participants
```

These commands can be run in the `psql` interactive terminal after connecting to your database:

```bash
psql -U your_db_user -d appointment_db
```

Replace `your_db_user` and `appointment_db` with your actual database username and name.

### 6. Run the Development Server

```bash
python manage.py runserver
```

### 7. Access the Application

Open your browser and navigate to: `http://127.0.0.1:8000/`

## 📖 Usage Guide

### User Registration and Login

1. Visit the login page
2. Enter any username to login (user will be created automatically if it doesn't exist)
3. Alternatively, register a new account at `/users/register/`

### Creating Appointments

1. Click "Create Appointment" from the navigation
2. Fill in the appointment details:
   - Title and description
   - Start date/time and end date/time (in your preferred timezone)
   - Select participants
3. The system will validate that the appointment falls within working hours for all participants

### Viewing Appointments

- The homepage displays all your upcoming appointments
- Times are automatically converted to your preferred timezone
- Appointments show creator and participant information

### Managing Profile

- Access your profile from the navigation dropdown
- Update your name and preferred timezone

## 🔌 API Endpoints

### User API

- `GET /users/api/` - Get current user information
- `GET /users/api/<user_id>/` - Get specific user information

Example response:
```json
{
  "id": "uuid",
  "username": "john_doe",
  "name": "John Doe",
  "preferred_timezone": "America/New_York"
}
```

## 📁 Project Structure

```
appointment_system/
├── appointment_system/          # Main Django project
│   ├── settings.py             # Django settings
│   ├── urls.py                 # Main URL configuration
│   └── wsgi.py                 # WSGI configuration
├── users/                      # User management app
│   ├── models.py               # User model
│   ├── views.py                # User views
│   ├── forms.py                # User forms
│   └── backends.py             # Custom authentication backend
├── appointments/               # Appointment management app
│   ├── models.py               # Appointment model
│   ├── views.py                # Appointment views
│   ├── forms.py                # Appointment forms
│   ├── utils.py                # Timezone utilities
│   └── urls.py                 # Appointment URLs
├── templates/                  # HTML templates
├── static/                     # Static files (CSS, JS)
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── report.md                   # Implementation report
└── answers.md                  # Technical questions answers
```

## 🧪 Testing

### Manual Testing Checklist

- [ ] User registration and login
- [ ] Session expiry after 1 hour
- [ ] Appointment creation with timezone validation
- [ ] Timezone display in appointment list
- [ ] Working hours validation (08:00-17:00)
- [ ] Multiple participants timezone handling
- [ ] User profile editing
- [ ] API endpoints functionality

### Sample Test Cases

1. Login Test: Enter username "testuser" → Should create user and log in
2. Appointment Creation: Create appointment at 10:00 UTC for user in UTC → Should succeed
3. Timezone Validation: Create appointment at 18:00 UTC for user in UTC → Should fail
4. Multi-participant: Create appointment with participants in different timezones → Should validate all

## 📚 Documentation

- [Implementation Report](report.md): Detailed analysis of the implementation


## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 📸 Screenshots

*(Add screenshots here when available)*

### Login Page
Simple login form with username input.

### Appointment List
Displays upcoming appointments with timezone-adjusted times.

### Create Appointment
Form for scheduling new appointments with participant selection.

## 🎥 Video Demo

*(Add video demo link here when available)*

A demonstration video showing the application features and timezone handling.

## 🆘 Support

For support, please open an issue in the GitHub repository or contact the development team.

## 📝 Summary

The User Appointment Management System is a complete Django application that provides:

- User Management: Simple username-based authentication with automatic user creation
- Appointment Scheduling: Full CRUD operations for appointments with timezone-aware validation
- Timezone Support: Automatic conversion and validation across multiple timezones
- Database Integration: PostgreSQL with efficient querying and data integrity
- API Access: RESTful endpoints for user data
- Responsive UI: Bootstrap-based interface for desktop and mobile

The system ensures all appointments respect working hours (08:00-17:00) for all participants, regardless of their timezone, and displays times in each user's preferred timezone.

---

Note: This application uses PostgreSQL as the database. Ensure your database is properly configured before running the application. The application is designed for development and testing purposes.
