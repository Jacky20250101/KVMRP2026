from django.urls import path
from B0004 import views
app_name = 'B0004'

urlpatterns = [
    path('', views.main, name='main'),
]