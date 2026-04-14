from django.urls import path
from S0002 import views
app_name = 'S0002'

urlpatterns = [
    path('', views.main, name='main'),
]