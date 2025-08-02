# Todo List API Documentation
https://roadmap.sh/projects/todo-list-api
## Overview
RESTful API for task management with JWT authentication, built with:

- Django 5.1.3
- Django REST Framework 3.16.0
- SimpleJWT 5.5.1 (for JWT authentication)
- Django-Filter 25.1 (for advanced filtering)

## Installation

1. Clone the repository:
```bash
git clone [repository-url]
cd todo-list-api
```

2. Create and activate virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate  # Windows
```

3. Install dependencies:
```bash
pip install Django==5.1.3 djangorestframework==3.16.0 djangorestframework-simplejwt==5.5.1 django-filter==25.1
or just pip install -r requirements.txt
```

4. Configure database in `settings.py`

5. Run migrations:
```bash
python manage.py migrate
```

6. Create superuser:
```bash
python manage.py createsuperuser
```

7. Run development server:
```bash
python manage.py runserver
```

## API Endpoints

### Authentication
- `POST /auth/register/` - User registration
- `POST /auth/login/` - Obtain JWT tokens
- `POST /auth/refresh/` - Refresh access token

### Tasks
- `GET /api/tasks/` - List all tasks (paginated)
- `POST /api/tasks/` - Create new task
- `GET /api/tasks/<id>/` - Get task details
- `PUT /api/tasks/<id>/` - Update task
- `DELETE /api/tasks/<id>/` - Delete task

## Features

### Authentication
- JWT token-based authentication
- Access token (15 min expiry)
- Refresh token (7 day expiry)
- Token rotation on refresh

### Task Management
- Full CRUD operations
- User-specific task ownership
- Advanced filtering (title, creation date)
- Pagination (default 10 items per page)

### Security
- Rate limiting (1000 requests/day for users)
- Password hashing
- Token revocation

## Testing
Run all tests:
```bash
python manage.py test todo.tests.test_views
```

## Dependencies
- Django==5.1.3
- djangorestframework==3.16.0
- djangorestframework-simplejwt==5.5.1
- django-filter==25.1

## License
MIT License