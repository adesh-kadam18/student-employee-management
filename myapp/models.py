from django.db import models
class student(models.Model):
    first_name=models.CharField(max_length=30)
    last_name=models.CharField(max_length=30)
    email=models.EmailField()
    
class person(models.Model):
    pname=models.CharField(max_length=30)
    address=models.CharField(max_length=40)
    age=models.IntegerField(default=0)
    
class employee(models.Model):
    empid=models.IntegerField(default=0)
    ename=models.CharField(max_length=30)
    esalary=models.IntegerField(default=0)
    eage=models.IntegerField(default=0)
    
    