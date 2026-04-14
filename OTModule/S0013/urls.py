from django.urls import path
from S0013 import views
app_name = 'S0013'

urlpatterns = [
    path('', views.main, name='main'),
]