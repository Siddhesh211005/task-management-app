# Task Management Application

A full-stack task management system built with Django REST Framework and React, featuring JWT authentication and MySQL database integration. This application allows users to securely register, log in, and manage their personal tasks with complete isolation between users.

## 📋 Project Overview

This is a secure task management application designed for internship evaluation. It demonstrates:
- RESTful API design with Django REST Framework
- JWT-based authentication
- User-specific data isolation
- Modern React frontend with functional components
- MySQL database integration
- Clean, modular architecture

## 🛠️ Tech Stack

### Backend
- **Django 4.2.7** - Python web framework
- **Django REST Framework 3.14.0** - RESTful API toolkit
- **djangorestframework-simplejwt 5.3.0** - JWT authentication
- **MySQL** - Relational database
- **mysqlclient 2.2.0** - MySQL database adapter
- **django-cors-headers 4.3.0** - CORS handling

### Frontend
- **React 18.2.0** - JavaScript library for UI
- **React Router DOM 6.20.0** - Client-side routing
- **Axios 1.6.2** - HTTP client for API calls
- **CSS** - Styling

## 📁 Folder Structure

```
task-management-app/
│
├── backend/                          # Django backend
│   ├── task_manager/                 # Main Django project
│   │   ├── __init__.py
│   │   ├── settings.py               # Django settings with MySQL & JWT config
│   │   ├── urls.py                   # Main URL routing
│   │   ├── wsgi.py                   # WSGI application
│   │   └── asgi.py                   # ASGI application
│   │
│   ├── users/                        # Authentication app
│   │   ├── __init__.py
│   │   ├── models.py                 # Uses Django's built-in User model
│   │   ├── serializers.py            # Registration & login serializers
│   │   ├── views.py                  # Register & login views
│   │   ├── urls.py                   # Auth endpoints routing
│   │   ├── apps.py
│   │   └── admin.py
│   │
│   ├── tasks/                        # Task management app
│   │   ├── __init__.py
│   │   ├── models.py                 # Task model with user FK
│   │   ├── serializers.py            # Task serializer
│   │   ├── views.py                  # Task CRUD viewset
│   │   ├── urls.py                   # Task endpoints routing
│   │   ├── apps.py
│   │   └── admin.py
│   │
│   ├── manage.py                     # Django management script
│   └── requirements.txt              # Python dependencies
│
├── frontend/                         # React frontend
│   ├── public/
│   │   └── index.html                # HTML template
│   │
│   ├── src/
│   │   ├── components/
│   │   │   └── ProtectedRoute.js     # Route protection component
│   │   │
│   │   ├── pages/
│   │   │   ├── Register.js           # User registration page
│   │   │   ├── Login.js              # User login page
│   │   │   ├── Dashboard.js          # Task list & management
│   │   │   ├── AddTask.js            # Create new task
│   │   │   └── EditTask.js           # Edit existing task
│   │   │
│   │   ├── services/
│   │   │   └── api.js                # Axios configuration with JWT
│   │   │
│   │   ├── App.js                    # Main app component with routing
│   │   ├── App.css                   # Application styles
│   │   └── index.js                  # React entry point
│   │
│   ├── package.json                  # Node dependencies
│   └── .gitignore
│
└── README.md                         # This file
```

## 🔌 API Endpoints

### Authentication Endpoints

#### Register User
```http
POST /api/users/register/
Content-Type: application/json

Request Body:
{
  "username": "string",
  "email": "string",
  "password": "string",
  "password2": "string"
}

Response (201 Created):
{
  "message": "User registered successfully",
  "username": "string",
  "email": "string"
}
```

#### Login User
```http
POST /api/users/login/
Content-Type: application/json

Request Body:
{
  "username": "string",
  "password": "string"
}

Response (200 OK):
{
  "message": "Login successful",
  "access": "jwt_access_token",
  "refresh": "jwt_refresh_token",
  "user": {
    "id": 1,
    "username": "string",
    "email": "string"
  }
}
```

### Task Endpoints (All require JWT authentication)

#### List User's Tasks
```http
GET /api/tasks/
Authorization: Bearer <access_token>

Response (200 OK):
[
  {
    "id": 1,
    "title": "string",
    "description": "string",
    "status": "Pending | In Progress | Completed",
    "user": "username",
    "created_at": "datetime",
    "updated_at": "datetime"
  }
]
```

#### Create Task
```http
POST /api/tasks/
Authorization: Bearer <access_token>
Content-Type: application/json

Request Body:
{
  "title": "string",
  "description": "string",
  "status": "Pending | In Progress | Completed"
}

Response (201 Created):
{
  "id": 1,
  "title": "string",
  "description": "string",
  "status": "string",
  "user": "username",
  "created_at": "datetime",
  "updated_at": "datetime"
}
```

#### Retrieve Single Task
```http
GET /api/tasks/{id}/
Authorization: Bearer <access_token>

Response (200 OK):
{
  "id": 1,
  "title": "string",
  "description": "string",
  "status": "string",
  "user": "username",
  "created_at": "datetime",
  "updated_at": "datetime"
}
```

#### Update Task
```http
PUT /api/tasks/{id}/
Authorization: Bearer <access_token>
Content-Type: application/json

Request Body:
{
  "title": "string",
  "description": "string",
  "status": "Pending | In Progress | Completed"
}

Response (200 OK):
{
  "id": 1,
  "title": "string",
  "description": "string",
  "status": "string",
  "user": "username",
  "created_at": "datetime",
  "updated_at": "datetime"
}
```

#### Delete Task
```http
DELETE /api/tasks/{id}/
Authorization: Bearer <access_token>

Response (204 No Content)
```

## 🔐 JWT Authentication Flow

```
┌─────────────┐                  ┌─────────────┐
│   Client    │                  │   Server    │
│  (React)    │                  │  (Django)   │
└──────┬──────┘                  └──────┬──────┘
       │                                │
       │  1. POST /api/users/register/  │
       │  (username, email, password)   │
       │───────────────────────────────>│
       │                                │
       │  2. User Created               │
       │<───────────────────────────────│
       │                                │
       │  3. POST /api/users/login/     │
       │  (username, password)          │
       │───────────────────────────────>│
       │                                │
       │  4. JWT Tokens (access/refresh)│
       │<───────────────────────────────│
       │                                │
       │  5. Store tokens in localStorage│
       │                                │
       │  6. GET /api/tasks/            │
       │  Authorization: Bearer <token> │
       │───────────────────────────────>│
       │                                │
       │  7. Verify JWT & Return Data   │
       │<───────────────────────────────│
       │                                │
       │  8. On Logout: Clear tokens    │
       │                                │
```

### Authentication Details:
1. **Registration**: User creates account with hashed password
2. **Login**: Server validates credentials and generates JWT tokens
3. **Storage**: Frontend stores access token in localStorage
4. **Authorization**: Frontend attaches token to all API requests via Authorization header
5. **Validation**: Backend validates JWT on each protected endpoint
6. **User Isolation**: Queryset filtering ensures users only see their own tasks
7. **Logout**: Frontend clears localStorage tokens

## 🗄️ Database Schema

### Users Table (Django's built-in auth_user)
```sql
CREATE TABLE auth_user (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(150) UNIQUE NOT NULL,
    email VARCHAR(254) NOT NULL,
    password VARCHAR(128) NOT NULL,
    first_name VARCHAR(150),
    last_name VARCHAR(150),
    is_active BOOLEAN DEFAULT TRUE,
    is_staff BOOLEAN DEFAULT FALSE,
    is_superuser BOOLEAN DEFAULT FALSE,
    date_joined DATETIME NOT NULL,
    last_login DATETIME
);
```

### Tasks Table
```sql
CREATE TABLE tasks_task (
    id INT PRIMARY KEY AUTO_INCREMENT,
    title VARCHAR(200) NOT NULL,
    description TEXT,
    status VARCHAR(20) NOT NULL DEFAULT 'Pending',
    user_id INT NOT NULL,
    created_at DATETIME NOT NULL,
    updated_at DATETIME NOT NULL,
    FOREIGN KEY (user_id) REFERENCES auth_user(id) ON DELETE CASCADE
);

CREATE INDEX idx_user_id ON tasks_task(user_id);
CREATE INDEX idx_status ON tasks_task(status);
```

### Entity Relationship
```
┌─────────────────┐         1:N        ┌─────────────────┐
│   auth_user     │──────────────────>│   tasks_task    │
├─────────────────┤                    ├─────────────────┤
│ id (PK)         │                    │ id (PK)         │
│ username        │                    │ title           │
│ email           │                    │ description     │
│ password        │                    │ status          │
│ ...             │                    │ user_id (FK)    │
└─────────────────┘                    │ created_at      │
                                       │ updated_at      │
                                       └─────────────────┘
```

## ⚙️ Setup and Run Instructions

### Prerequisites

Before running this application, ensure you have:
- **Python 3.8+** installed
- **Node.js 14+** and npm installed
- **MySQL 8.0+** installed and running
- Git (optional, for version control)

### Step 1: Clone or Download the Project

```bash
# If using git
git clone <repository-url>
cd task-management-app

# Or extract the ZIP file and navigate to the directory
```

### Step 2: MySQL Database Setup

1. **Start MySQL server**

2. **Create the database**:
```bash
# Login to MySQL
mysql -u root -p

# Create database
CREATE DATABASE task_management_db;

# Exit MySQL
EXIT;
```

3. **Update database credentials** in `backend/task_manager/settings.py`:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'task_management_db',
        'USER': 'root',              # Your MySQL username
        'PASSWORD': 'your_password',  # Your MySQL password
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

### Step 3: Backend Setup

1. **Navigate to backend directory**:
```bash
cd backend
```

2. **Create and activate virtual environment** (recommended):

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

3. **Install Python dependencies**:
```bash
pip install -r requirements.txt
```

4. **Run database migrations**:
```bash
python manage.py makemigrations
python manage.py migrate
```

5. **Create superuser** (optional, for admin access):
```bash
python manage.py createsuperuser
```

6. **Start Django development server**:
```bash
python manage.py runserver
```

The backend API will be available at `http://localhost:8000`

### Step 4: Frontend Setup

1. **Open a new terminal** and navigate to frontend directory:
```bash
cd frontend
```

2. **Install Node dependencies**:
```bash
npm install
```

3. **Start React development server**:
```bash
npm start
```

The frontend application will automatically open at `http://localhost:3000`

## 🚀 Using the Application

### Complete User Journey

1. **Register a New Account**
   - Navigate to `http://localhost:3000`
   - Click "Register here"
   - Fill in username, email, password, and confirm password
   - Click "Register"
   - You'll be redirected to the login page

2. **Login**
   - Enter your username and password
   - Click "Login"
   - Upon success, you'll be redirected to the dashboard

3. **View Dashboard**
   - See all your tasks (initially empty for new users)
   - Tasks are displayed as cards with title, description, status, and dates

4. **Create a Task**
   - Click "Add New Task" button
   - Fill in:
     - Title (required)
     - Description (optional)
     - Status (Pending/In Progress/Completed)
   - Click "Create Task"
   - You'll be redirected to the dashboard with your new task

5. **Edit a Task**
   - On the dashboard, click "Edit" on any task card
   - Modify the fields as needed
   - Click "Update Task"
   - Changes will be reflected immediately

6. **Delete a Task**
   - Click "Delete" on any task card
   - Confirm the deletion
   - Task will be removed from the list

7. **Logout**
   - Click "Logout" button in the dashboard header
   - You'll be redirected to the login page
   - JWT tokens are cleared from localStorage

### Testing User Isolation

1. Register and login as **User A**
2. Create several tasks
3. Logout
4. Register and login as **User B**
5. Notice that User B sees no tasks (not User A's tasks)
6. Create tasks for User B
7. Verify each user only sees their own tasks

## 🧪 Testing the API

You can test the API using tools like Postman or curl:

### Register a user:
```bash
curl -X POST http://localhost:8000/api/users/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "email": "test@example.com",
    "password": "Test@1234",
    "password2": "Test@1234"
  }'
```

### Login:
```bash
curl -X POST http://localhost:8000/api/users/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "password": "Test@1234"
  }'
```

### Create a task (replace TOKEN with actual JWT):
```bash
curl -X POST http://localhost:8000/api/tasks/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer TOKEN" \
  -d '{
    "title": "My First Task",
    "description": "This is a test task",
    "status": "Pending"
  }'
```

### Get all tasks:
```bash
curl -X GET http://localhost:8000/api/tasks/ \
  -H "Authorization: Bearer TOKEN"
```

## 📝 Key Features

✅ **User Authentication**
- Secure registration with password hashing
- JWT-based login with access and refresh tokens
- Protected routes requiring authentication

✅ **Task Management**
- Create, read, update, and delete tasks
- Three status options: Pending, In Progress, Completed
- Timestamps for creation and updates

✅ **User Isolation**
- Users can only view and modify their own tasks
- Backend filtering ensures data privacy
- No cross-user data access

✅ **Clean UI**
- Simple, intuitive interface
- Responsive design
- Clear visual status indicators
- Smooth user experience

✅ **RESTful API**
- Standard HTTP methods
- Proper status codes
- Input validation
- Error handling

## 🔧 Configuration Notes

- **Backend Port**: Django runs on `http://localhost:8000`
- **Frontend Port**: React runs on `http://localhost:3000`
- **Database**: MySQL on `localhost:3306`
- **JWT Token Lifetime**: 5 hours (configurable in settings.py)
- **CORS**: Enabled for localhost:3000

## 🐛 Troubleshooting

### MySQL Connection Error
- Verify MySQL is running
- Check database credentials in `settings.py`
- Ensure `task_management_db` database exists

### Port Already in Use
- Backend: Change port with `python manage.py runserver 8001`
- Frontend: React will prompt to use another port

### JWT Authentication Fails
- Check if token is expired (5-hour lifetime)
- Logout and login again to get new token
- Verify token is being sent in Authorization header

### Module Not Found Errors
- Ensure virtual environment is activated (backend)
- Run `pip install -r requirements.txt` again
- For frontend, run `npm install` again

## 📄 License

This project is created for educational and internship evaluation purposes.

## 👨‍💻 Author

Created as a full-stack task management application demonstrating Django REST Framework, React, and JWT authentication.
