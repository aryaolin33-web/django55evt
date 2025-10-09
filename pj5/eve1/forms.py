from django import forms 
from.models import Booking
 
class DateInput(forms.DateInput):
    input_type='date'
class BookingForm(forms.ModelForm):
    class Meta:
        model=Booking
        fields='__all__'
        widgets={'booking_date':DateInput(),}
        labels={
            "c_name":"coustomer name",
            "c_phone":"coustomer phone",
            "c_email":"coustomer email",
        }