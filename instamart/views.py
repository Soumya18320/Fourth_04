from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def Chocolate(request):
    return HttpResponse('<h1>KITKAT <b>Have a Break</h1>')

def Ice_Cream(request):
    return HttpResponse('<h1>Try Amul_Butter_Scotche in BLR Because its not avilabele in Your Nearest Store</h1>')