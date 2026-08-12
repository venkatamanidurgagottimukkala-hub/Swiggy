from instamart.views import *
from django.urls import path
app_name="delicious"
urlpatterns=[
    path('cake/', cake, name='cake'),
    path('Drink/', Drink, name='Drink')
]