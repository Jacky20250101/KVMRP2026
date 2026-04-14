from django.urls import path
from P0012 import views
app_name = 'P0012'

urlpatterns = [
    path('', views.main, name='main'),
]