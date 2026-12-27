# Django Web Framework Basics

## About This Project

This project covers the fundamentals of the **Django Web Framework** using Python.

Django is a high-level Python web framework used to develop secure, scalable, and maintainable web applications.

It follows the **MVT (Model-View-Template)** architecture, which helps developers organize application code into separate components.

In this project, I cover the basic concepts required to understand Django and create a Django project from scratch.

---

# 1. Introduction to Django

### What is Django?

Django is an open-source Python web framework used for backend web development.

It provides built-in features that help developers create web applications without implementing everything from scratch.

Using Django, we can:
- Build dynamic websites.
- Handle HTTP requests and responses.
- Connect applications with databases.
- Manage users and authentication.
- Create APIs.
- Handle forms and validations.
- Manage application URLs.
- Build admin dashboards.

### Why Django?

- Built using Python.
- Provides built-in security features.
- Includes an ORM for database operations.
- Provides an admin interface.
- Supports reusable applications.
- Follows a structured architecture.
- Suitable for small and large applications.

---

# 2. Understanding Django Architecture (MVT)

Django follows the **MVT architecture**.

MVT stands for:

- Model
- View
- Template

### 1. Model

The Model handles the data and database structure.

It defines:
- Database tables.
- Fields.
- Relationships.
- Data operations.

Example: A Student model can contain name, email, age, and department.

### 2. View

The View handles the application logic.

It:
- Receives HTTP requests.
- Processes application logic.
- Interacts with models.
- Returns HTTP responses.

### 3. Template

The Template handles the presentation layer.

It is used to display dynamic data using HTML and Django Template Language (DTL).

### MVT Workflow

```text
         User / Browser
                |
                | HTTP Request
                v
             urls.py
                |
                v
             views.py
                |
          --------------
          |            |
          v            v
       models.py    Template
          |            |
          v            |
       Database        |
          |            |
          --------------
                |
                v
          HTTP Response
                |
                v
          User / Browser
```

---

# 3. Setting Up the Development Environment

Before creating a Django project, we need Python and a code editor.

### Step 1: Check Python Version

```bash
python --version
```

### Step 2: Create a Project Folder

```bash
mkdir django-basics
cd django-basics
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

A virtual environment creates an isolated Python environment for a project.

It helps us:
- Manage project-specific packages.
- Avoid dependency conflicts.
- Maintain different package versions for different projects.

### Step 4: Activate Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```cmd
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

After activation, the terminal usually displays `(venv)`.

### Step 5: Install Django

```bash
pip install django
```

### Step 6: Check Django Version

```bash
django-admin --version
```

### Step 7: Deactivate Virtual Environment

```bash
deactivate
```

---

# 4. Creating a Django Project

A Django project is the main container that holds the configuration and applications of a website.

### Create a Project

```bash
django-admin startproject config
```

Here:
- `django-admin` is Django's command-line utility.
- `startproject` creates a new Django project.
- `config` is the project package name.

### Move into the Project Folder

```bash
cd config
```

### Project Structure

```text
config/
│
├── manage.py
│
└── config/
    ├── __init__.py
    ├── settings.py
    ├── urls.py
    ├── asgi.py
    └── wsgi.py
```

### Understanding Project Files

#### 1. manage.py

This is the command-line utility used to manage the Django project.

It helps us:
- Run the development server.
- Create applications.
- Run database migrations.
- Create superusers.
- Execute Django management commands.

Example:

```bash
python manage.py runserver
```

#### 2. settings.py

This file contains the main configuration of the Django project.

It manages:
- Installed applications.
- Database configuration.
- Middleware.
- Templates.
- Static files.
- Security settings.
- Debug mode.
- Allowed hosts.

#### 3. urls.py

This file manages URL routing.

It connects URLs with their corresponding views.

Example:

```python
from django.urls import path
from . import views

urlpatterns = [
    path("home/", views.home, name="home"),
]
```

#### 4. asgi.py

ASGI stands for Asynchronous Server Gateway Interface.

It provides an entry point for running Django applications with ASGI-compatible servers, including support for asynchronous communication.

#### 5. wsgi.py

WSGI stands for Web Server Gateway Interface.

It provides an entry point for running Django applications with WSGI-compatible servers.

#### 6. __init__.py

This file tells Python that the directory can be treated as a Python package.

---

# 5. Running the Django Development Server

After creating the project, we can start the development server.

```bash
python manage.py runserver
```

By default, Django runs at:

```text
http://127.0.0.1:8000/
```

### Important Terms

| Term | Meaning |
|---|---|
| localhost | Refers to your own computer |
| 127.0.0.1 | Loopback IP address |
| 8000 | Default Django development server port |
| runserver | Starts the development server |
| Debug mode | Displays detailed error information during development |

**Note:** The Django development server is intended for development, not production deployment.

---

# 6. Creating a Django App

A Django project can contain multiple applications.

An app is a module that handles a particular functionality of the project.

For example, an e-commerce project can contain:

- accounts – User registration and login.
- products – Product management.
- orders – Order management.
- payments – Payment processing.

### Create an App

Run this command inside the directory containing `manage.py`:

```bash
python manage.py startapp accounts
```

### App Structure

```text
accounts/
│
├── migrations/
│   └── __init__.py
│
├── __init__.py
├── admin.py
├── apps.py
├── models.py
├── tests.py
└── views.py
```

### Understanding App Files

#### 1. models.py

Defines the database models.

Example:

```python
from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    age = models.IntegerField()
```

#### 2. views.py

Contains the application logic and handles HTTP requests.

Example:

```python
from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to Django")
```

#### 3. admin.py

Used to register models with Django's built-in admin panel.

#### 4. apps.py

Contains the configuration of the Django application.

#### 5. tests.py

Used to write automated tests for the application.

#### 6. migrations/

Stores migration files that describe changes to database models.

#### 7. __init__.py

Makes the application directory a Python package.

---

# 7. Registering an App in settings.py

After creating an app, we need to register it in the project settings.

Open:

```text
config/settings.py
```

Find:

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
]
```

Add your application:

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    'accounts',
]
```

Now Django knows that the `accounts` app is part of the project.

---

# 8. Understanding URLs and Views

URLs and views work together to handle browser requests.

### URL

A URL identifies a particular resource or endpoint in an application.

Example:

```text
http://127.0.0.1:8000/home/
```

### View

A view receives the request and returns a response.

Example:

```python
from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to My Django Project")
```

### Creating App-Level URLs

Django projects can maintain separate URL files for individual apps.

Create a new file:

```text
accounts/urls.py
```

Add:

```python
from django.urls import path
from . import views

urlpatterns = [
    path("home/", views.home, name="home"),
]
```

### Connecting App URLs to Project URLs

Open the main project `urls.py` file.

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("accounts.urls")),
]
```

Now the application URL is connected to the project.

Visit:

```text
http://127.0.0.1:8000/home/
```

You should see:

```text
Welcome to My Django Project
```

---

# 9. Understanding Models and Databases

A database stores application data.

Django uses an ORM (Object Relational Mapper) to interact with databases using Python code instead of writing SQL for every operation.

### What is ORM?

ORM connects Python classes and objects with database tables and records.

For example:

```python
class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
```

This model represents a database table.

### Common Django Model Fields

| Field | Purpose |
|---|---|
| CharField | Stores short text |
| TextField | Stores long text |
| IntegerField | Stores integers |
| FloatField | Stores floating-point numbers |
| BooleanField | Stores True or False |
| EmailField | Stores email addresses |
| DateField | Stores dates |
| DateTimeField | Stores dates and times |
| ForeignKey | Defines a many-to-one relationship |
| OneToOneField | Defines a one-to-one relationship |
| ManyToManyField | Defines a many-to-many relationship |

### Understanding Migrations

Migrations help Django apply model changes to the database.

#### Create Migrations

```bash
python manage.py makemigrations
```

#### Apply Migrations

```bash
python manage.py migrate
```

Difference:

| Command | Purpose |
|---|---|
| makemigrations | Creates migration files from model changes |
| migrate | Applies migrations to the database |

---

# 10. Understanding Django Admin

Django provides a built-in administration interface.

It allows authorized users to manage application data through a browser.

### Create a Superuser

```bash
python manage.py createsuperuser
```

Django asks for:
- Username.
- Email.
- Password.

### Register a Model in admin.py

```python
from django.contrib import admin
from .models import Student

admin.site.register(Student)
```

### Open Admin Panel

Start the server:

```bash
python manage.py runserver
```

Visit:

```text
http://127.0.0.1:8000/admin/
```

Log in using your superuser credentials.

---

# 11. Understanding Important Django Terms

| Term | Meaning |
|---|---|
| Project | Main container of the Django application |
| App | Individual module responsible for specific functionality |
| MVT | Model-View-Template architecture |
| Model | Defines database structure |
| View | Handles request processing and response generation |
| Template | Defines the presentation layer |
| URL Routing | Connects URLs with views |
| ORM | Allows database operations using Python objects |
| Migration | Records and applies database schema changes |
| Middleware | Processes requests and responses globally |
| Settings | Contains project configuration |
| QuerySet | Represents a collection of database objects |
| Admin | Built-in administration interface |
| Superuser | User with full administrative permissions |
| Static Files | CSS, JavaScript, and image files |
| Media Files | Files uploaded by users |
| Request | Information sent from a client to the server |
| Response | Information returned from the server to the client |
| WSGI | Synchronous server interface |
| ASGI | Asynchronous server interface |

---

# 12. Understanding the Complete Django Workflow

When a user opens a webpage, the following process generally happens:

1. The browser sends an HTTP request.
2. Django receives the request.
3. URL routing checks the requested URL.
4. The matching view is called.
5. The view performs the required application logic.
6. The view may interact with models and the database.
7. The view may render a template with data.
8. Django sends an HTTP response to the browser.

### Workflow Diagram

```text
         Browser
            |
            | HTTP Request
            v
       Django Server
            |
            v
          urls.py
            |
            v
          views.py
            |
       -------------
       |           |
       v           v
    models.py   templates
       |
       v
    Database
       |
       -------------
            |
            v
      HTTP Response
            |
            v
         Browser
```

---

# 13. Complete Beginner Project Structure

After creating the project and app, the structure looks like this:

```text
django-basics/
│
├── venv/
│
└── config/
    │
    ├── manage.py
    │
    ├── config/
    │   ├── __init__.py
    │   ├── settings.py
    │   ├── urls.py
    │   ├── asgi.py
    │   └── wsgi.py
    │
    └── accounts/
        ├── migrations/
        │   └── __init__.py
        │
        ├── __init__.py
        ├── admin.py
        ├── apps.py
        ├── models.py
        ├── tests.py
        ├── views.py
        └── urls.py
```

---

# 14. Important Django Commands

| Command | Purpose |
|---|---|
| `python -m venv venv` | Create virtual environment |
| `pip install django` | Install Django |
| `django-admin --version` | Check Django version |
| `django-admin startproject config` | Create Django project |
| `python manage.py startapp accounts` | Create Django app |
| `python manage.py runserver` | Start development server |
| `python manage.py makemigrations` | Create migration files |
| `python manage.py migrate` | Apply database migrations |
| `python manage.py createsuperuser` | Create admin user |
| `python manage.py showmigrations` | Display migration status |
| `python manage.py check` | Check project for common issues |
| `python manage.py shell` | Open Django interactive shell |

---

# 15. Recommended Learning Order

Learn Django in the following order:

1. Understand what Django is.
2. Understand MVT architecture.
3. Learn virtual environments.
4. Install Django.
5. Create a Django project.
6. Understand project structure.
7. Run the development server.
8. Create Django applications.
9. Understand `settings.py`.
10. Understand `urls.py`.
11. Learn views and HTTP requests.
12. Understand models and database basics.
13. Learn migrations.
14. Understand templates.
15. Explore the Django admin panel.
16. Understand middleware and static files.

---

# 16. Learning Outcome

After completing this project, I understood how to:

- Understand Django and its architecture.
- Set up a Python virtual environment.
- Install and configure Django.
- Create and manage Django projects.
- Create reusable Django applications.
- Understand the purpose of important Django files.
- Configure application settings.
- Connect URLs with views.
- Understand models and database interaction.
- Understand migrations and ORM.
- Run the Django development server.
- Create a Django superuser.
- Understand the basic request-response lifecycle.

---

## Conclusion

Django is a powerful Python web framework used to build backend applications.

Understanding its project structure, MVT architecture, URL routing, views, models, and settings is the foundation for becoming a Django backend developer.

**My goal:** To understand Django fundamentals before moving into advanced backend development and Django REST Framework.
