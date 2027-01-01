from django.urls import path
from django.http import HttpResponse

def documents_home(request):
    return HttpResponse("Documents App Working")

urlpatterns = [
    path('', documents_home, name='documents_home'),
]