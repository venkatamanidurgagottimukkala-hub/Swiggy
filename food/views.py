from django.shortcuts import render
from django.http import HttpResponse

def cake(request):
    return HttpResponse("Chocolate cake")

def Drink(request):
    return HttpResponse("Mountain dew")

# Create your views here.
