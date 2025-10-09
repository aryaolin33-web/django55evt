from django.db import models

# Create your models here.
class Event(models.Model):
    event_name=models.CharField(max_length=255)
    event_desc=models.CharField(max_length=255)
    event_image=models.ImageField(upload_to='event')
    def __str__(self):
        return self.event_name
      
class Booking(models.Model):
    c_name=models.CharField(max_length=255)
    c_phone=models.CharField(max_length=10)
    c_email=models.EmailField()
    booking_date=models.DateField()
    booking_on=models.DateField(auto_now=True)   