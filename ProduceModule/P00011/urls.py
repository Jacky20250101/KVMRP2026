from django.urls import path
from P00011 import views
app_name = 'P00011'

urlpatterns = [
    path('', views.main, name='main'),
]