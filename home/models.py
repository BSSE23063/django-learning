from django.db import models

# Create your models here.

class Home(models.Model):
    StreetNo=models.CharField(max_length=15)
    age=models.IntegerField(max_length=3)
    location=models.CharField(max_length=100)
    House_Pic=models.ImageField(upload_to='home_pics/')
    Date=models.DateTimeField(auto_now_add=True)
