from pharmacy.views import *
from django.urls import path

app_name='Health'
urlpatterns=[
    path('cold/',cold,name='cold'),
    path('headache/',headache,name='headache')
]