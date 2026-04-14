from django.urls import path
from B0003 import views
app_name = 'B0003'

urlpatterns = [
    path('', views.main, name='main'),
]