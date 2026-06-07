from django.db import models

# Create your models here.
from django.db import models
from django.db import models


from django.db import models

# Admin Model
class Admin(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.email


# Student Model
class Student(models.Model):
    student_id = models.CharField(max_length=100, null=True, blank=True)
    name = models.CharField(max_length=100, null=True, blank=True)
    email = models.CharField(max_length=100, null=True, blank=True)
    department = models.CharField(max_length=100, null=True, blank=True)
    semester = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return self.email