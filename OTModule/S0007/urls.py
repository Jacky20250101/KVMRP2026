from django.urls import path
from S0007 import views
app_name = 'S0007'

urlpatterns = [
    path('', views.main, name='main'),
]