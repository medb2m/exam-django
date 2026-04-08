# Part 3: Views, URLs, Templates & User Associations

---

## 1. URL Configuration

### Project urls.py (guide_project/urls.py)

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('products/', include('ProductApp.urls')),
    path('orders/', include('OrderApp.urls')),
    path('auth/', include('django.contrib.auth.urls')),  # Login/logout
]
```

### App urls.py (ProductApp/urls.py)

```python
from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('<int:pk>/', views.product_detail, name='product_detail'),
    path('<int:pk>/order/', views.create_order, name='create_order'),
]
```

**URL patterns:**
- `''` = empty = list (e.g. /products/)
- `'<int:pk>/'` = capture integer as pk (e.g. /products/5/)
- `name='product_list'` = use in templates: `{% url 'product_list' %}`

---

## 2. Basic Views

### Function-based views (simple, good for exam)

```python
from django.shortcuts import render, get_object_or_404, redirect
from .models import Product

def product_list(request):
    products = Product.objects.all().order_by('name')
    return render(request, 'products/product_list.html', {'products': products})

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'products/product_detail.html', {'product': product})
```

---

## 3. Templates

### Template location

- Option A: `ProductApp/templates/products/product_list.html`
- Option B: Project-level `templates/products/product_list.html` (add to TEMPLATES DIRS)

### Basic template (product_list.html)

```html
<h1>Products</h1>
{% if user.is_authenticated %}
    <p>Hello {{ user.username }}! <a href="{% url 'logout' %}">Logout</a></p>
{% else %}
    <p><a href="{% url 'login' %}">Login</a></p>
{% endif %}

<ul>
{% for product in products %}
    <li>
        {{ product.name }} - {{ product.price }}
        <a href="{% url 'product_detail' product.pk %}">View</a>
        {% if user.is_authenticated %}
        <a href="{% url 'create_order' product.pk %}">Order</a>
        {% endif %}
    </li>
{% empty %}
    <li>No products</li>
{% endfor %}
</ul>
```

### Template tags you need

```django
{% if user.is_authenticated %} ... {% endif %}
{{ user.username }}
{% url 'view_name' %}
{% url 'product_detail' product.pk %}
{% for item in items %} ... {% empty %} ... {% endfor %}
```

---

## 4. User Authentication - Login/Logout

### Using Django's built-in auth

Add to urls.py:
```python
path('auth/', include('django.contrib.auth.urls')),
```

This gives you:
- `/auth/login/` - Login
- `/auth/logout/` - Logout

### Custom login view (if you need custom template)

```python
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect
from django.contrib import messages

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('product_list')
        messages.error(request, "Invalid credentials")
    return render(request, 'registration/login.html')

def logout_view(request):
    logout(request)
    return redirect('product_list')
```

### Create login template

**Location:** `templates/registration/login.html`

```html
<form method="post">
    {% csrf_token %}
    <input type="text" name="username" placeholder="Username">
    <input type="password" name="password" placeholder="Password">
    <button type="submit">Login</button>
</form>
```

---

## 5. MOST IMPORTANT: User Associations

**Scenario:** Client (logged-in user) creates an Order (association: Client + Product).

### The key: request.user

When a user is logged in, `request.user` is the current Client/User object.

### View: Create order with current user

```python
def create_order(request, pk):
    # 1. Check if user is logged in
    if not request.user.is_authenticated:
        return redirect('login')
    
    # 2. Get the product
    product = get_object_or_404(Product, pk=pk)
    
    # 3. Create association: current user + product
    Order.objects.create(
        client=request.user,   # <-- THE KEY: use request.user!
        product=product,
        quantity=1
    )
    
    return redirect('my_orders')
```

### View: List current user's orders only

```python
def my_orders(request):
    if not request.user.is_authenticated:
        return redirect('login')
    
    # Filter by current user only!
    orders = Order.objects.filter(client=request.user)
    return render(request, 'orders/my_orders.html', {'orders': orders})
```

### Model (Order = association)

```python
class Order(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE)  # User
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    order_date = models.DateTimeField(auto_now_add=True)
```

---

## 6. Login Redirect (settings.py)

Add to settings.py so login redirects correctly:

```python
LOGIN_REDIRECT_URL = '/products/'
LOGOUT_REDIRECT_URL = '/products/'
LOGIN_URL = '/auth/login/'
```

---

## 7. Protect view (require login)

```python
from django.contrib.auth.decorators import login_required

@login_required
def create_order(request, pk):
    # User is guaranteed to be logged in here
    ...
```

---

## 8. Summary: User Association Flow

1. **User logs in** → `request.user` = Client object
2. **User clicks "Order"** → Goes to create_order view
3. **View creates** `Order(client=request.user, product=product)`
4. **To show user's orders** → `Order.objects.filter(client=request.user)`

This pattern works for: Reservations, Orders, Reviews, Comments, etc.
