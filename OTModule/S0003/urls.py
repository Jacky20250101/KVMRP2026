from django.urls import path
from S0003 import views
app_name = 'S0003'

urlpatterns = [
    path('', views.main, name='main'),
]