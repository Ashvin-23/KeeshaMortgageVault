from django.urls import path
from django.http import HttpResponse

def dashboard_home(request):
    return HttpResponse("Dashboard App Working")

urlpatterns = [
    path('', dashboard_home, name='dashboard_home'),
]