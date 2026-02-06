from django.db import models

from user_app.models import *

# Create your models here.
class Expense(models.Model):
    
    catogery_choice = [('food','food'),
                      ('travel','travel'),
                      ('shoping','shoping'),
                      ('rent','rent'),
                      ('other','other')]
    
    catogery = models.CharField(max_length=50,choices=catogery_choice)
    
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    
    title = models.CharField(max_length= 100)
    
    amount = models.DecimalField(max_digits=10,decimal_places=2)
    
    payment_date = models.DateField()
    
    created_date = models.DateTimeField(auto_now_add=True)