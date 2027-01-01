from django.urls import path
from django.http import HttpResponse

def index(request):
    return HttpResponse("Accounts App Working")

urlpatterns = [
    path('', index, name='accounts_home'),
]