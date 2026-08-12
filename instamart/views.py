from django.shortcuts import render
from django.http import HttpResponse

def cake(request):
    return HttpResponse("Vanilla cake")

def Drink(request):
    return HttpResponse("Fizz")

# Create your views here.
