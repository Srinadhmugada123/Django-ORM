from django.db import models

# Create your models here.
class Department(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name

class Student(models.Model):
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    roll_number = models.IntegerField(unique=True)
    age = models.IntegerField()
    branch = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=20)
    email = models.EmailField(unique=True)
    is_active =models.BooleanField(default=True)
    join_date =models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """
        String representation of the Student instance

        Returns a string containing the student's ID, name, roll number, age, branch, phone number, email, active status, and join date.

        :return: A string representation of the Student instance
        """
        return (
        f"ID: {self.id} | "
        f"Name: {self.name} | "
        f"Department: {self.department}"
        f"Roll No: {self.roll_number} | "
        f"Age: {self.age} | "
        f"Branch: {self.branch} | "
        f"Phone: {self.phone_number} | "
        f"Email: {self.email} | "
        f"Active: {self.is_active} | "
        f"Join Date: {self.join_date.strftime('%Y-%m-%d %H:%M:%S')}"
    )