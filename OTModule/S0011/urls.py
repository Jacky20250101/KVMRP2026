from django.urls import path
from S0011 import views
app_name = 'S0011'

urlpatterns = [
    path('', views.main, name='main'),
]