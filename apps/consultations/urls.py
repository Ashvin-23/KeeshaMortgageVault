from django.urls import path
from django.http import HttpResponse

def consultations_home(request):
    return HttpResponse("Consultations App Working")

urlpatterns = [
    path('', consultations_home, name='consultations_home'),
]