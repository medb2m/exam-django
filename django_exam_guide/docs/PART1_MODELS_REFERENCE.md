# Part 1: Complete Model Reference - All Field Types & Constraints

This document covers **all possible field types and constraints** you might see in a Django exam.

---

## 1. How to Create an Entity (Model) Correctly

### Basic Structure

```python
from django.db import models

class MyModel(models.Model):
    # Fields go here
    pass
    
    def __str__(self):
        return "Human-readable representation"  # For admin and shell
```

**Rules:**
- Every model inherits from `models.Model`
- Always define `__str__` for admin display
- Put models in `models.py` of your app

---

## 2. All Common Field Types

| Field Type | Use Case | Example |
|------------|----------|---------|
| `CharField` | Short text | `name = models.CharField(max_length=100)` |
| `TextField` | Long text | `description = models.TextField()` |
| `IntegerField` | Whole numbers | `quantity = models.IntegerField()` |
| `PositiveIntegerField` | Positive numbers only | `stock = models.PositiveIntegerField()` |
| `FloatField` | Decimal numbers | `price = models.FloatField()` |
| `DecimalField` | Precise decimals (money) | `price = models.DecimalField(max_digits=10, decimal_places=2)` |
| `BooleanField` | True/False | `is_active = models.BooleanField(default=True)` |
| `DateField` | Date only | `birth_date = models.DateField()` |
| `DateTimeField` | Date + time | `created_at = models.DateTimeField(auto_now_add=True)` |
| `EmailField` | Email validation | `email = models.EmailField()` |
| `URLField` | URL validation | `website = models.URLField()` |
| `ForeignKey` | Many-to-one relation | `category = models.ForeignKey(Category, on_delete=models.CASCADE)` |
| `ManyToManyField` | Many-to-many | `tags = models.ManyToManyField(Tag)` |
| `OneToOneField` | One-to-one | `profile = models.OneToOneField(Profile, on_delete=models.CASCADE)` |

---

## 3. All Possible Field Constraints (Variables)

### 3.1 Common Arguments (work on most fields)

```python
# NULL and BLANK (different!)
# null=True  -> Database can store NULL
# blank=True -> Form validation allows empty (for forms/admin)
name = models.CharField(max_length=100, null=True, blank=True)

# DEFAULT value
is_active = models.BooleanField(default=True)
quantity = models.IntegerField(default=0)

# UNIQUE - no duplicates in database
email = models.EmailField(unique=True)
username = models.CharField(max_length=150, unique=True)

# PRIMARY KEY (instead of auto id)
client_id = models.CharField(max_length=100, primary_key=True)

# CHOICES - dropdown of fixed options
STATUS_CHOICES = [
    ('draft', 'Draft'),
    ('published', 'Published'),
]
status = models.CharField(max_length=20, choices=STATUS_CHOICES)

# HELP TEXT (shows in admin)
name = models.CharField(max_length=100, help_text="Enter product name")

# VERBOSE NAME (label in admin)
name = models.CharField(max_length=100, verbose_name="Product Name")
```

### 3.2 CharField/TextField specific

```python
# max_length is REQUIRED for CharField
name = models.CharField(max_length=255)
```

### 3.3 Numeric validators

```python
from django.core.validators import MinValueValidator, MaxValueValidator

price = models.DecimalField(
    max_digits=10,
    decimal_places=2,
    validators=[MinValueValidator(0), MaxValueValidator(9999.99)]
)
```

### 3.4 Date/DateTime specific

```python
# auto_now_add=True -> Set once when created (never updated)
created_at = models.DateTimeField(auto_now_add=True)

# auto_now=True -> Updated every time the object is saved
updated_at = models.DateTimeField(auto_now=True)
```

### 3.5 ForeignKey - CRITICAL for exams

```python
# on_delete options (MUST know for exam!):
# CASCADE   -> Delete child when parent deleted (e.g. delete orders when client deleted)
# PROTECT   -> Prevent deletion if children exist
# SET_NULL  -> Set to NULL (requires null=True)
# SET_DEFAULT -> Set to default value
# DO_NOTHING -> Do nothing (can cause errors!)

category = models.ForeignKey(
    Category,
    on_delete=models.CASCADE,
    related_name='products'  # Access: category.products.all()
)
```

### 3.6 Validators (Custom & Built-in)

```python
from django.core.validators import (
    MinLengthValidator,
    MaxLengthValidator,
    RegexValidator,
    EmailValidator,
)
from django.core.exceptions import ValidationError

# Built-in validators
name = models.CharField(
    max_length=100,
    validators=[
        MinLengthValidator(5, "Name must be at least 5 characters"),
        MaxLengthValidator(100),
    ]
)

# Regex validator
phone = models.CharField(
    max_length=20,
    validators=[
        RegexValidator(
            regex=r'^\+?1?\d{9,15}$',
            message="Enter a valid phone number"
        )
    ]
)

# Custom validator (function)
def validate_gmail(value):
    if not value.endswith('@gmail.com'):
        raise ValidationError("Email must be @gmail.com")

email = models.EmailField(validators=[validate_gmail])
```

### 3.7 Model clean() - Cross-field validation

```python
from django.core.exceptions import ValidationError

class Reservation(models.Model):
    checkin_date = models.DateField()
    checkout_date = models.DateField()
    
    def clean(self):
        super().clean()  # Always call parent!
        
        if self.checkin_date and self.checkout_date:
            if self.checkout_date < self.checkin_date:
                raise ValidationError({
                    'checkout_date': "Checkout must be after checkin"
                })
```

---

## 4. Custom User Model (AbstractUser)

When exam asks for "Client" or custom user:

```python
from django.contrib.auth.models import AbstractUser

class Client(AbstractUser):
    # Add custom fields (AbstractUser already has username, password, etc.)
    client_id = models.CharField(max_length=100, primary_key=True)
    phone = models.CharField(max_length=20, blank=True)
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}"
```

**Don't forget in settings.py:**
```python
AUTH_USER_MODEL = 'UserApp.Client'
```

**Important:** Set AUTH_USER_MODEL BEFORE first migrate! If you already migrated, you need a fresh database.

---

## 5. Complete Example Model (All concepts)

```python
from django.db import models
from django.core.validators import MinLengthValidator, RegexValidator, MinValueValidator
from django.core.exceptions import ValidationError
from datetime import date

class Category(models.Model):
    name = models.CharField(max_length=100, validators=[MinLengthValidator(3)])
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name

class Product(models.Model):
    TYPE_CHOICES = [('simple', 'Simple'), ('premium', 'Premium')]
    
    name = models.CharField(max_length=200)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    product_type = models.CharField(max_length=10, choices=TYPE_CHOICES)
    price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name
```
