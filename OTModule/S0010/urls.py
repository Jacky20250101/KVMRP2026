from django.urls import path
from S0010 import views
app_name = 'S0010'

urlpatterns = [
    path('', views.main, name='main'),
]