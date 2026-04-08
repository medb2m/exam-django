# Part 2: Admin Dashboard - Complete Reference

---

## 1. Register Models in Admin

**Location:** `YourApp/admin.py`

```python
from django.contrib import admin
from .models import Category, Product, Order

# Method 1: @admin.register decorator (recommended)
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    pass

# Method 2: admin.site.register
admin.site.register(Product, ProductAdmin)
```

---

## 2. All Admin Options (list_display, search_fields, etc.)

### 2.1 list_display

**What columns to show in the list view:**

```python
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    # Simple: tuple of field names
    list_display = ('id', 'name', 'category', 'price', 'is_available')
    
    # Dynamic: all fields except some (useful for many fields)
    list_display = [f.name for f in Product._meta.fields 
                    if f.name not in ['created_at', 'updated_at']]
```

### 2.2 search_fields

**Enable search bar - which fields to search:**

```python
search_fields = ('name', 'category__name')  # category__name = related field
search_fields = ['name']  # List also works
```

**Important:** If you use `autocomplete_fields`, the related model MUST have `search_fields`!

### 2.3 list_filter

**Sidebar filters - filter by field values:**

```python
list_filter = ('category', 'is_available', 'product_type')
list_filter = ('category',)  # Single filter
```

### 2.4 list_per_page

**Pagination - items per page:**

```python
list_per_page = 10
list_per_page = 3  # For exam: small number to see pagination
```

### 2.5 autocomplete_fields

**Dropdown with search instead of full list (for ForeignKey with many records):**

```python
# Category must have search_fields in CategoryAdmin!
autocomplete_fields = ['category']
```

### 2.6 list_editable

**Edit directly in list view (fields must be in list_display):**

```python
list_display = ('name', 'price', 'is_available')
list_editable = ('price', 'is_available')
```

### 2.7 ordering

**Default sort order:**

```python
ordering = ('name',)           # Ascending
ordering = ('-created_at',)    # Descending (minus sign)
ordering = ['category', '-price']
```

### 2.8 readonly_fields

**Show but don't allow edit:**

```python
readonly_fields = ('created_at', 'updated_at')
```

### 2.9 Custom List Filter (Advanced - for exam)

```python
from django.contrib import admin

class InStockFilter(admin.SimpleListFilter):
    title = 'In Stock'
    parameter_name = 'in_stock'
    
    def lookups(self, request, model_admin):
        return (
            ('yes', 'Yes'),
            ('no', 'No'),
        )
    
    def queryset(self, request, queryset):
        if self.value() == 'yes':
            return queryset.filter(stock__gt=0)
        if self.value() == 'no':
            return queryset.filter(stock=0)
        return queryset

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_filter = (InStockFilter,)
```

---

## 3. Complete Example (from exam-project style)

```python
from django.contrib import admin
from .models import Category, Product, Order

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'description')
    search_fields = ('name',)  # Required for autocomplete in ProductAdmin

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'category', 'price', 'is_available')
    list_filter = ('category', 'is_available')
    search_fields = ('name',)
    list_per_page = 5
    autocomplete_fields = ['category']  # Needs search_fields in Category

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'client', 'product', 'quantity', 'order_date')
    list_filter = ('order_date',)
    search_fields = ('client__username', 'product__name')
```
