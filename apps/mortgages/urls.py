from django.urls import path
from django.http import HttpResponse

def mortgages_home(request):
    return HttpResponse("Mortgages App Working")

urlpatterns = [
    path('', mortgages_home, name='mortgages_home'),
]