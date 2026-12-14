from django.db import models

class Student(models.Model):
    roll_no = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=100)
    std = models.CharField(max_length=20)
    marks = models.FloatField()

    def __str__(self):
        return self.name