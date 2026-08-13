from food.views import *
from django.urls import path

app_name='secondapp'
urlpatterns=[

    path('biriyani/',biriyani,name='biriyani'),
    path('pizza/',pizza,name='pizza')
]