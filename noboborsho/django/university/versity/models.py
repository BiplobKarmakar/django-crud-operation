from django.db import models

# Create your models here.

class StudentInfo(models.Model):
    firstname=models.CharField(max_length=20)
    lastname=models.CharField(max_length=20)
    dept=models.CharField(max_length=20)
    district=models.CharField(max_length=20)

    def __str__(self):
        return self.firstname
    
class TeacherInfo(models.Model):
    name=models.CharField(max_length=50)    
    dept=models.CharField(max_length=50)
    age = models.PositiveIntegerField()   
    designation=models.CharField(max_length=50) 


    def __str__(self):
        return self.name   
    
class ManagementInfo(models.Model):
    adminname=models.CharField(max_length=30)    
    role=models.CharField(max_length=30)    
    salary=models.PositiveIntegerField() 


    def __str__(self):
        return self.adminname   
