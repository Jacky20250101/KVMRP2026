from django.urls import path
from S0009 import views
app_name = 'S0009'

urlpatterns = [
    path('', views.main, name='main'),
]