from django.urls import path
from django.http import HttpResponse
from . import views

def mortgages_home(request):
    return HttpResponse("Mortgages App Working")

urlpatterns = [
    path('', mortgages_home, name='mortgages_home'),
    path('calculator/', views.calculator, name='mortgage_calculator')
]