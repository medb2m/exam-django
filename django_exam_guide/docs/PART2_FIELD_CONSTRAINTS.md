# Part 2: All Field Constraints - Exam Coverage

Complete reference of **all constraints** you might need in a Django university exam.

---

## 1. Database-Level Constraints

| Constraint | Syntax | Example |
|------------|--------|---------|
| **null** | `null=True/False` | Allow NULL in DB |
| **blank** | `blank=True/False` | Allow empty in forms |
| **unique** | `unique=True` | No duplicates |
| **primary_key** | `primary_key=True` | Primary key |
| **default** | `default=value` | Default value |
| **db_index** | `db_index=True` | Create index for faster search |

```python
email = models.EmailField(unique=True)
client_id = models.CharField(max_length=100, primary_key=True)
is_active = models.BooleanField(default=True)
name = models.CharField(max_length=100, null=True, blank=True)
```

---

## 2. Length Constraints

| Constraint | Field | Example |
|------------|-------|---------|
| **max_length** | CharField, TextField (optional) | `CharField(max_length=100)` |
| **max_digits** | DecimalField | `DecimalField(max_digits=10, decimal_places=2)` |
| **decimal_places** | DecimalField | See above |

---

## 3. Choice Constraints

```python
STATUS_CHOICES = [
    ('draft', 'Draft'),
    ('pub', 'Published'),
]
status = models.CharField(max_length=10, choices=STATUS_CHOICES)
```

---

## 4. Validators (Validation Constraints)

### Built-in Validators

```python
from django.core.validators import (
    MinLengthValidator,
    MaxLengthValidator,
    MinValueValidator,
    MaxValueValidator,
    RegexValidator,
    EmailValidator,
    URLValidator,
)

# MinLengthValidator
name = models.CharField(
    max_length=100,
    validators=[MinLengthValidator(5, "Min 5 characters")]
)

# MinValueValidator / MaxValueValidator
price = models.DecimalField(
    max_digits=10, decimal_places=2,
    validators=[MinValueValidator(0), MaxValueValidator(10000)]
)

# RegexValidator
room_number = models.CharField(
    max_length=50,
    validators=[
        RegexValidator(
            regex=r'^Room[A-Za-z]\d+$',
            message="Format: RoomX123"
        )
    ]
)
```

### Custom Validator (Function)

```python
from django.core.exceptions import ValidationError

def validate_gmail(value):
    if not value.endswith('@gmail.com'):
        raise ValidationError("Must be @gmail.com")

email = models.EmailField(validators=[validate_gmail])
```

---

## 5. Relationship Constraints (ForeignKey)

### on_delete (MUST KNOW!)

| Option | Effect |
|--------|--------|
| `CASCADE` | Delete children when parent deleted |
| `PROTECT` | Raise error if children exist |
| `SET_NULL` | Set to NULL (need null=True) |
| `SET_DEFAULT` | Set to default value |
| `DO_NOTHING` | Do nothing (risky!) |

```python
category = models.ForeignKey(
    Category,
    on_delete=models.CASCADE,
    related_name='products',
    null=True,      # Optional relation
    blank=True,
)
```

---

## 6. Date/Time Auto Constraints

```python
created_at = models.DateTimeField(auto_now_add=True)  # Set on create
updated_at = models.DateTimeField(auto_now=True)      # Update on save
```

---

## 7. Model clean() - Cross-Field Validation

For constraints that involve multiple fields (e.g., date comparison):

```python
def clean(self):
    super().clean()
    
    if self.start_date and self.end_date:
        if self.end_date < self.start_date:
            raise ValidationError({
                'end_date': "End must be after start"
            })
```

**Important:** Call `full_clean()` or use ModelForm for clean() to run! Admin does this automatically.

---

## 8. Quick Reference Cheat Sheet

| Need | Use |
|------|-----|
| Short text | CharField(max_length=N) |
| Long text | TextField() |
| Integer | IntegerField() |
| Positive int | PositiveIntegerField() |
| Decimal/Money | DecimalField(max_digits=10, decimal_places=2) |
| True/False | BooleanField(default=True) |
| Date | DateField() |
| Date+Time | DateTimeField() |
| Email | EmailField() |
| Relation 1-N | ForeignKey(Other, on_delete=CASCADE) |
| Relation N-N | ManyToManyField(Other) |
| Unique | unique=True |
| Optional | null=True, blank=True |
| Default | default=value |
| Min length | MinLengthValidator(N) |
| Min value | MinValueValidator(N) |
| Regex | RegexValidator(regex=r'...') |
| Custom | def validate_x(value): raise ValidationError |
