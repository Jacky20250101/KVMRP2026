from django.urls import path
from M0005 import views
app_name = 'M0005'

urlpatterns = [
    path('', views.main, name='main'),
]