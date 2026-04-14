from django.urls import path
from P0005 import views
app_name = 'P0005'

urlpatterns = [
    path('', views.main, name='main'),
]