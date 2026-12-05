
# TaskFlow – Task Management System

TaskFlow is a web-based task management application built using Python and Django. It helps users organize, manage, track, and complete their daily tasks through a clean and user-friendly dashboard.

## Features

- User registration and login
- Secure authentication and logout
- Personal dashboard with task statistics
- Create, view, update, and delete tasks
- Task priority management (Low, Medium, High)
- Task status tracking (Pending, In Progress, Completed)
- Search and filter tasks
- Sort tasks by date and priority
- Task pagination
- Due date and overdue task indicators
- User profile management
- Password change functionality
- User-specific task access and security
- Django automated tests

## Technologies Used

- Python
- Django
- SQLite
- HTML5
- CSS3
- Bootstrap
- Git and GitHub

## Project Structure

```text
TaskFlow/
│
├── accounts/
│   ├── migrations/
│   ├── templates/
│   ├── tests.py
│   ├── forms.py
│   ├── urls.py
│   └── views.py
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── tasks/
│   ├── migrations/
│   ├── templates/
│   ├── tests.py
│   ├── models.py
│   ├── forms.py
│   ├── urls.py
│   └── views.py
│
├── templates/
│   └── base.html
│
├── manage.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Mahitha-1015/TaskFlow.git
```

### 2. Navigate to the project directory

```bash
cd TaskFlow
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply database migrations

```bash
python manage.py migrate
```

### 7. Start the development server

```bash
python manage.py runserver
```

Open your browser and visit:

http://127.0.0.1:8000/accounts/login/

## Running Tests

Run all automated tests using:

```bash
python manage.py test
```

The project currently includes 10 automated tests covering task management, account functionality, and security.

## Future Improvements

- Email notifications and reminders
- Task deadline notifications
- REST API integration
- Deployment to a cloud platform

## Author

**Mahitha**

GitHub: https://github.com/Mahitha-1015

## License

This project is developed for educational and portfolio purposes.

## Screenshots

### Dashboard
![TaskFlow Dashboard](screenshots/dashboard.png)

### My Tasks
![Task Management](screenshots/tasks.png)

### Login Page
![TaskFlow Login](screenshots/login.png)
