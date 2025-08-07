# 🐍 Django ORM Practice Notes

This repository contains models and practice queries for mastering **Django ORM (Object Relational Mapper)**. The project includes two models: `Department` and `Student`, and covers **basic to advanced CRUD operations** using Django's ORM.

---

## 📦 Models

### Department Model
```python
class Department(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
```

### Student Model
```python
class Student(models.Model):
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    roll_number = models.IntegerField(unique=True)
    age = models.IntegerField()
    branch = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=20)
    email = models.EmailField(unique=True)
    is_active = models.BooleanField(default=True)
    join_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"ID: {self.id} | Name: {self.name} | Department: {self.department}"
```

---

## ✅ ORM Topics Covered

- Model creation and migrations
- Creating single and bulk records
- Updating records
- Deleting records
- Basic filters (`filter()`, `get()`, `all()`)
- Using `exclude()`, `order_by()`, `distinct()`
- Related model queries using ForeignKey
- Boolean filters
- Date and time-based filtering
- Aggregation: `count()`, `exists()`
- Using `Q` objects for complex lookups (`AND`, `OR`, `NOT`)
- Lookup expressions: `contains`, `startswith`, `gt`, `range`, etc.

---

## 💻 Basic ORM Queries

### Create
```python
# Create one record
Department.objects.create(name="CSE")

# Create multiple students
Student.objects.bulk_create([
    Student(name="Alice", roll_number=1, age=22, branch="CSE", phone_number="1234567890", email="alice@example.com", department_id=1),
    Student(name="Bob", roll_number=2, age=20, branch="ECE", phone_number="1234567891", email="bob@example.com", department_id=1),
])
```

### Read
```python
Student.objects.all()
Student.objects.get(id=1)
Student.objects.filter(branch="CSE")
```

### Update
```python
student = Student.objects.get(id=1)
student.age = 23
student.save()
```

### Delete
```python
Student.objects.get(id=1).delete()
```

---

## 🔍 Advanced ORM Queries

### String-based Lookups
```python
Student.objects.filter(name__contains="a")
Student.objects.filter(name__icontains="a")
Student.objects.filter(name__startswith="A")
Student.objects.filter(name__endswith="n")
```

### Number-based Lookups
```python
Student.objects.filter(age__gt=21)
Student.objects.filter(age__range=(20, 25))
```

### Date-based Lookups
```python
from datetime import date, timedelta
from django.utils import timezone

Student.objects.filter(join_date__year=2025)
Student.objects.filter(join_date__gte=timezone.now() - timedelta(days=7))
```

### Boolean, Exists, Count
```python
Student.objects.filter(is_active=True)
Student.objects.count()
Student.objects.filter(age__gt=21).exists()
```

### Combining with `Q`
```python
from django.db.models import Q

Student.objects.filter(Q(age__gt=21) | Q(branch="CSE"))
```

---

## 🧠 Related Model Queries

```python
# Get all students from CSE department
Student.objects.filter(department__name="CSE")
```

---

## 🗂️ Meta Options

### Example:
```python
class Student(models.Model):
    class Meta:
        ordering = ['-join_date']  # Default order by join date descending
        verbose_name_plural = "Students"
```

---

## 🛠️ Custom Model Methods

```python
class Student(models.Model):
    def full_info(self):
        return f"Name: {self.name}, Email: {self.email}, Branch: {self.branch}"
```

---

## 📅 Last Updated: 2025-08-07
