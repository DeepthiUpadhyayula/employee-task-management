# Employee Task Management Platform

##  Project Overview

The Employee Task Management Platform is a role-based web application built using Django.  
It helps organizations manage projects, assign tasks to employees, track task progress, and view analytics.

The system supports three roles:
- **Admin**
- **Manager**
- **Employee**

Each role has different access and responsibilities.

---

##  Features Implemented So Far

###  Authentication & Authorization
- Custom User model with role field
- Roles: ADMIN, MANAGER, EMPLOYEE
- Role-based access control using decorators
- Login & logout functionality

---

### Role-wise Functionality

#### Admin
- Access Django Admin panel
- Create and manage users
- Create projects, tasks, and notifications
- Assign roles to users

#### Manager
- View analytics dashboard
- Monitor task progress
- View project-wise and status-wise task data
- Receive notifications

####  Employee
- View assigned tasks
- Tasks displayed **project-wise**
- Update task status
- View personal notifications

---

###  Project & Task Management
- Projects can have multiple tasks
- Each task includes:
  - Title
  - Description
  - Deadline
  - Status (TODO / IN_PROGRESS / DONE)
  - Assigned employee
- Tasks are grouped neatly by project on the employee dashboard

---

###  Analytics Dashboard
- Total tasks count
- Completed tasks count
- Pending tasks count
- Overdue tasks count
- Completion percentage
- Charts:
  - Tasks by status
  - Tasks by project

---

###  Notifications
- Notifications linked to individual users
- Displayed in descending order (latest first)
- Separate notifications page

---

###  User Interface
- Clean and responsive UI
- Reusable base template
- Clear separation of:
  - Dashboard
  - My Tasks
  - Notifications
  - Analytics
- Role-focused navigation

---

##  Tech Stack

- **Backend:** Django 6.x
- **Database:** MySQL
- **Frontend:** HTML, CSS (Django Templates)
- **Charts:** Chart.js
- **Authentication:** Django Auth with Custom User Model

---

## Project Structure

employee_task_management_platform/
│
├── accounts/ # Custom user model & roles
├── projects/ # Project management
├── tasks/ # Task assignment & tracking
├── analytics/ # Dashboard & reports
├── notifications/ # User notifications
├── templates/ # Base and shared templates
├── static/ # CSS & assets
├── manage.py
└── README.md

##  Setup Instructions

### 1 Clone Repository

```bash
git clone https://github.com/<sathwikaganji>/Employee-Task-Management.git
cd employee-task-management
## screenshots

![alt text](1.png)
![alt text](2.png)
![alt text](3.png)
![alt text](4.png)

## commands
## create virtual environment

python -m venv venv
venv\Scripts\activate

## Install Dependencies

pip install django mysqlclient

##database

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'employee_task_db',
        'USER': 'django',
        'PASSWORD': 'django123',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}


## Run Migrations

python manage.py makemigrations
python manage.py migrate

## Create Superuser

python manage.py createsuperuser

## Run Server

python manage.py runserver

## open browser

http://127.0.0.1:8000/

## role testing

| Role     | Login Access       | Redirect Page       |
| -------- | ------------------ | ------------------- |
| Admin    | `/admin/`          | Admin Panel         |
| Manager  | `/analytics/`      | Analytics Dashboard |
| Employee | `/tasks/employee/` | My Tasks            |





