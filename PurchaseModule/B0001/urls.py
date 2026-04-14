from django.urls import path
from B0001 import views
app_name = 'B0001'

urlpatterns = [
    path('', views.main, name='main'),
]