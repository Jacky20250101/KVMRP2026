from django.urls import path
from S0008 import views
app_name = 'S0008'

urlpatterns = [
    path('', views.main, name='main'),
]