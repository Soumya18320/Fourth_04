from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def cold(request):
    return HttpResponse('<h1>If you feel cold ,Take ManCold</h1>')

def headache(request):
    return HttpResponse('<h1>If you suffer of hedache ,take Paracetamol</h1>')