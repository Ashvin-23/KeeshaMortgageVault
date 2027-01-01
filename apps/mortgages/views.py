from django.shortcuts import render

def calculator(request):
    return render(request, 'public/calculator.html')