from django.urls import path
from S0005 import views
app_name = 'S0005'

urlpatterns = [
    path('', views.main, name='main'),
]