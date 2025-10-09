from django.shortcuts import render
# Create your views here.
from .models import Event
from.models import Booking
from.forms import BookingForm
def index(request):
    return render(request,'index.html')
def about(request):
    return render(request,'about.html')
def contact(request):
    return render(request,'contact.html')
def venue(request):
    return render(request,'venue.html')
def event(request):
    dict_event={
        'event':Event.objects.all()
    }
    return render (request,'event.html',dict_event)

def booking(request):
    if request.method=="POST":
       form=BookingForm(request.POST)
       if form.is_valid(): # Process form data
         form.save()
         return render(request, 'conf.html')
    form = BookingForm()
    dict_form={
      'form':form
     }

    return render(request,'booking.html',dict_form)
    #from validate

