# Quick Setup Guide

Follow these steps to quickly set up and run the application:

## 1. MySQL Setup
```bash
mysql -u root -p
CREATE DATABASE task_management_db;
EXIT;
```

Update `backend/task_manager/settings.py` with your MySQL password.

## 2. Backend Setup
```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

Backend runs at: http://localhost:8000

## 3. Frontend Setup (New Terminal)
```bash
cd frontend
npm install
npm start
```

Frontend runs at: http://localhost:3000

## 4. Test the Application

1. Go to http://localhost:3000
2. Register a new account
3. Login with your credentials
4. Create, edit, and delete tasks
5. Test user isolation by creating another account

## Default Credentials for Testing
You can create test users with any credentials you choose during registration.

## API Testing
Use the endpoints documented in README.md to test the API directly.
