# Django Exam Guide - Complete Documentation

This project is a **step-by-step documentation** for Django university exams. It covers all parts you need to know, with simple examples for beginners.

---

## Table of Contents

1. [Part 1: Project Setup, Settings & Models](#part-1-project-setup-settings--models)
2. [Part 2: Admin Dashboard](#part-2-admin-dashboard)
3. [Part 3: Views, URLs, Templates & User Associations](#part-3-views-urls-templates--user-associations)

---

## Part 1: Project Setup, Settings & Models

### 1.1 Project Settings (settings.py)

Your `settings.py` must match the exam requirements. Key sections:

```python
# BASE_DIR = where your project lives
BASE_DIR = Path(__file__).resolve().parent.parent

# INSTALLED_APPS - Add your apps here!
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'UserApp',      # Your custom user app
    'ProductApp',   # Your apps
    'OrderApp',
]

# Custom User Model (if exam asks for Client/User)
AUTH_USER_MODEL = 'UserApp.Client'

# SQLite Database (default for exams)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Required at the end
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
```

### 1.2 How to Create Apps (Modules)

```bash
# Activate your virtual environment first!
# Windows: .\venv\Scripts\Activate.ps1
# Then run:
python manage.py startapp UserApp
python manage.py startapp ProductApp
python manage.py startapp OrderApp
```

**Important:** After creating an app, add it to `INSTALLED_APPS` in `settings.py`!

### 1.3 Generate SQLite Database from Models

```bash
# Step 1: Create migrations (Django reads your models and generates SQL)
python manage.py makemigrations

# Step 2: Apply migrations (creates/updates db.sqlite3)
python manage.py migrate
```

**If you get "No changes detected":** Make sure your app is in `INSTALLED_APPS`!

### 1.4 Model Creation - All Field Types & Constraints

See `docs/PART1_MODELS_REFERENCE.md` for the complete reference with all possible field variables.

---

## Part 2: Admin Dashboard

### 2.1 Register All Entities

Every model must be registered in `admin.py`:

```python
from django.contrib import admin
from .models import Category, Product

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'description')

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'category', 'price')
```

### 2.2 Admin Options (list_display, search_fields, etc.)

See `docs/PART2_ADMIN_REFERENCE.md` for all options.

### 2.3 All Field Constraints Reference

See `docs/PART2_FIELD_CONSTRAINTS.md` for exam coverage.

---

## Part 3: Views, URLs, Templates & User Associations

### 3.1 URL Configuration

**Project urls.py** (main):
```python
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('products/', include('ProductApp.urls')),
    path('orders/', include('OrderApp.urls')),
    path('auth/', include('django.contrib.auth.urls')),
]
```

**App urls.py** (ProductApp/urls.py):
```python
from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('<int:pk>/', views.product_detail, name='product_detail'),
]
```

### 3.2 User Authentication & Current User Associations

**Key concept:** When a user is logged in, use `request.user` to create associations.

Example: Client creates an Order (association between Client and Product):

```python
def create_order(request, product_id):
    if not request.user.is_authenticated:
        return redirect('login')
    
    product = get_object_or_404(Product, pk=product_id)
    # Create association: current user + product
    Order.objects.create(client=request.user, product=product, quantity=1)
    return redirect('my_orders')
```

See `docs/PART3_VIEWS_AND_AUTH.md` for full examples.

---

## Quick Start

```bash
cd django_exam_guide
.\venv\Scripts\Activate.ps1
python manage.py migrate
python manage.py createsuperuser  # For admin access
python manage.py runserver
```

Visit: http://127.0.0.1:8000/admin/
