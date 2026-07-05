from django.db import models

# Create your models here.
class Student(models.Model):
    name=models.CharField(max_length=20)
    email=models.EmailField()
    age=models.IntegerField()
    phone=models.CharField(max_length=10,null=True, blank=True)


    def __str__(self):
        return self.name