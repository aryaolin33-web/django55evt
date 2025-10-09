from django.urls import path
from . import views
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('',views.index,name='index'),
    path('about/',views.about,name='about'),
    path('contact/',views.contact,name='contact'),
    path('event/',views.event,name='event'),
    path('booking/',views.booking,name='booking'),
    path('venue/',views.venue,name='venue')
] +static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)