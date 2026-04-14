from django.urls import path
from S0004 import views
app_name = 'S0004'

urlpatterns = [
    path('', views.main, name='main'),
]