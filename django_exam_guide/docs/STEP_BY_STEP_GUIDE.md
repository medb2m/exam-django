# Django Exam - Step by Step Guide

Follow this guide in order. Each step builds on the previous.

---

## Step 1: Create Project & Apps

```bash
# Create project
django-admin startproject myproject .

# Create apps (modules)
python manage.py startapp UserApp
python manage.py startapp ProductApp
python manage.py startapp OrderApp
```

**Add apps to settings.py INSTALLED_APPS!**

---

## Step 2: Configure settings.py

```python
INSTALLED_APPS = [..., 'UserApp', 'ProductApp', 'OrderApp']
AUTH_USER_MODEL = 'UserApp.Client'  # If using custom user
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
```

---

## Step 3: Create Models

1. **UserApp/models.py** - Client (AbstractUser)
2. **ProductApp/models.py** - Category, Product
3. **OrderApp/models.py** - Order (Client + Product association)

See `PART1_MODELS_REFERENCE.md` for field types and constraints.

---

## Step 4: Generate SQLite Database

```bash
python manage.py makemigrations
python manage.py migrate
```

This creates `db.sqlite3` in your project root.

---

## Step 5: Register in Admin

In each app's `admin.py`:

```python
from django.contrib import admin
from .models import MyModel

@admin.register(MyModel)
class MyModelAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', ...)
    search_fields = ('name',)
```

See `PART2_ADMIN_REFERENCE.md` for all options.

---

## Step 6: Create Superuser (Admin Login)

```bash
python manage.py createsuperuser
```

**Note:** If using custom Client model, you need client_id. Use the admin to create clients, or create a custom management command.

---

## Step 7: Configure URLs

**Project urls.py:**
```python
urlpatterns = [
    path('admin/', admin.site.urls),
    path('products/', include('ProductApp.urls')),
    path('auth/', include('django.contrib.auth.urls')),
]
```

**App urls.py** (ProductApp/urls.py):
```python
urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('<int:pk>/', views.product_detail, name='product_detail'),
]
```

---

## Step 8: Create Views

```python
def product_list(request):
    products = Product.objects.all()
    return render(request, 'products/list.html', {'products': products})
```

---

## Step 9: Create Templates

Location: `app/templates/appname/template.html` or `templates/` (add to TEMPLATES DIRS)

---

## Step 10: User Associations

When logged-in user creates an order:

```python
Order.objects.create(client=request.user, product=product, quantity=1)
```

To list user's orders only:

```python
Order.objects.filter(client=request.user)
```

---

## Quick Commands Reference

| Command | Purpose |
|---------|---------|
| `python manage.py startapp Name` | Create app |
| `python manage.py makemigrations` | Generate migrations |
| `python manage.py migrate` | Apply migrations (create DB) |
| `python manage.py createsuperuser` | Create admin user |
| `python manage.py runserver` | Start dev server |
