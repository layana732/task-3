from django.db import models

# Create your models here.
class Employee(models.Model):
    empid = models.CharField(max_length=100)
    name = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    salary = models.IntegerField()
    designation = models.CharField(max_length=100)
    image = models.ImageField(upload_to='employees',null=True,blank=True)

    def __str__(self):
        return self.name