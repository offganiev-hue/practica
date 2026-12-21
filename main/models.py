from django.db import models
from django.contrib.auth.models import User


class Department(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name
    
    
    
class Doctor(models.Model):
    full_name = models.CharField(max_length=255)
    specializa = models.CharField(max_length=255)
    experiance = models.PositiveIntegerField()
    photo = models.ImageField(upload_to='doctors/', null=True, blank=True)
    department = models.ForeignKey(Department,on_delete=models.CASCADE, related_name='doctors')

    def __str__(self):
        return f'{self.full_name}'



class Appointment(models.Model):
    doctor = models.ForeignKey(Doctor,on_delete=models.CASCADE)
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    appoint_date = models.DateField()
    status = models.CharField(max_length=50,default='pending')

    def __str__(self):
        return f'{self.user.username} {self.doctor.full_name}'
