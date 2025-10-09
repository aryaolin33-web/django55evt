from django.contrib import admin
from .models import Event
from .models import Booking
# Register your models here.
admin.site.register(Event)
class Eve:
    def __str__(self):
        return self.event_name
class Book:
    def __str__(self):
        return self.c_name
class BookingAdmin(admin.ModelAdmin):
    list_display=('id','c_name','c_phone','c_email','booking_date','booking_on')
    
admin.site.register(Booking,BookingAdmin)
