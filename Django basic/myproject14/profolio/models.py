from django.db import models
 
# Create your models here.

class Student(models.Model):
    name = models.CharField(max_length=100) 
    age = models.IntegerField(int)
    email = models.EmailField(unique=True)
    city = models.CharField(max_length=100,default='unkown')

    def __str__(self):
        return self.name
 