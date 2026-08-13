from instamart.views import *
from django.urls import path

app_name='something'

urlpatterns=[
    path('Chocolate/',Chocolate,name='Chocolate'),
    path('Ice_Cream/',Ice_Cream,name='Ice_Cream')
]