from django.urls import path
from M0003 import views
app_name = 'M0003'

urlpatterns = [
    path('', views.main, name='main'),
]