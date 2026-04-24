from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Booking(models.Model):
    reason = models.CharField(max_length=100)
    # Remove auto_now_add=True to allow user input
    date = models.DateField() 
    time = models.TimeField()
    booked_by = models.ForeignKey(User, on_delete=models.CASCADE)