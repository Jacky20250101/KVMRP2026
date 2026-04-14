from django.urls import path
from P0007 import views
app_name = 'P0007'

urlpatterns = [
    path('', views.main, name='main'),
]