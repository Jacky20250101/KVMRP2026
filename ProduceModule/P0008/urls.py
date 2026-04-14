from django.urls import path
from P0008 import views
app_name = 'P0008'

urlpatterns = [
    path('', views.main, name='main'),
]