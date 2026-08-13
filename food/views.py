from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def biriyani(request):
    return HttpResponse('<h1>Hydrabadi Dum Biriyani from Biriyani_Zone</h1>')

def pizza(request):
    return HttpResponse('<h1>Chicken Pery pery Pizza Try it from toing</h1>')

