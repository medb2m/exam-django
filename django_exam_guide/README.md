# Django Exam Guide - Documentation Project

A **step-by-step Django documentation project** for university exam preparation. Covers all parts of a typical Django exam with simple, commented examples.

---

## What's Inside

| Part | Content |
|------|---------|
| **Part 1** | Settings, Models (all field types & constraints), Apps, SQLite |
| **Part 2** | Admin dashboard, Register entities, All constraints reference |
| **Part 3** | Views, URLs, Templates, User auth & associations |

---

## Quick Start

```bash
cd django_exam_guide
.\venv\Scripts\Activate.ps1   # Windows
python manage.py migrate
python manage.py createsuperuser   # Email must end with @gmail.com (see UserApp models)
python manage.py runserver
```

- **Admin:** http://127.0.0.1:8000/admin/
- **Products:** http://127.0.0.1:8000/products/
- **Login:** http://127.0.0.1:8000/auth/login/

---

## Documentation Files

| File | Description |
|------|-------------|
| `DOCUMENTATION.md` | Main overview & table of contents |
| `docs/STEP_BY_STEP_GUIDE.md` | Step-by-step exam workflow |
| `docs/SETTINGS_REFERENCE.md` | settings.py explained |
| `docs/PART1_MODELS_REFERENCE.md` | All field types & constraints |
| `docs/PART2_ADMIN_REFERENCE.md` | Admin options (list_display, etc.) |
| `docs/PART2_FIELD_CONSTRAINTS.md` | Field constraints cheat sheet |
| `docs/PART3_VIEWS_AND_AUTH.md` | Views, URLs, User associations |

---

## Project Structure

```
django_exam_guide/
├── guide_project/     # Project config (settings, urls)
├── UserApp/           # Custom user (Client)
├── ProductApp/        # Category, Product
├── OrderApp/          # Order (Client-Product association)
├── templates/         # Login, product list, etc.
├── docs/              # Documentation
└── DOCUMENTATION.md
```

---

## Key Exam Concepts Demonstrated

1. **Custom User (Client)** - AbstractUser, AUTH_USER_MODEL
2. **Models** - ForeignKey, choices, validators, clean()
3. **Admin** - list_display, search_fields, list_filter, autocomplete_fields
4. **User Associations** - Order created with `client=request.user`
5. **Login/Logout** - django.contrib.auth.urls, @login_required
