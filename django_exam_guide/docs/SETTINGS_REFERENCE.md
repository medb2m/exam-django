# settings.py - Complete Reference for Exam

Same structure as exam-project (bp_project). Key sections explained.

---

## 1. Paths

```python
BASE_DIR = Path(__file__).resolve().parent.parent
# Points to project root (where manage.py is)
```

---

## 2. INSTALLED_APPS

**Order matters for migrations!** Custom user app should be before apps that use it.

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'UserApp',      # Add your apps here
    'ProductApp',
    'OrderApp',
]
```

---

## 3. Database (SQLite - Exam Default)

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
```

---

## 4. Custom User Model

**MUST be set BEFORE first migrate!**

```python
AUTH_USER_MODEL = 'UserApp.Client'
```

---

## 5. Templates

```python
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],  # Project-level templates
        'APP_DIRS': True,  # Look in app/templates/
        ...
    },
]
```

---

## 6. Auth URLs (Login/Logout)

```python
LOGIN_REDIRECT_URL = '/products/'
LOGOUT_REDIRECT_URL = '/products/'
LOGIN_URL = '/auth/login/'
```

---

## 7. Other Important

```python
ROOT_URLCONF = 'guide_project.urls'
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
```
