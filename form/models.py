from django.db import models

# Create your models here.

class Student(models.Model):
    name = models.CharField(max_length=100)
    age=models.IntegerField(default=0)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=100,default='')

    def __str__(self):
        return self.name