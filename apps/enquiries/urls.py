from django.urls import path
from django.http import HttpResponse

def enquiries_home(request):
    return HttpResponse("Enquiries App Working")

urlpatterns = [
    path('', enquiries_home, name='enquiries_home'),
]