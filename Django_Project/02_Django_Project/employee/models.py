
from django.db import models

class Department(models.Model):
    dept_name = models.CharField(max_length=100)

    def __str__(self):
        return self.dept_name


class Employee(models.Model):
    emp_name = models.CharField(max_length=100)
    emp_salary = models.FloatField()
    emp_experience = models.IntegerField()
    department = models.ForeignKey(Department, on_delete=models.CASCADE)

    def __str__(self):
        return self.emp_name
