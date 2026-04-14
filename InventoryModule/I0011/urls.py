from django.urls import path
from I0011 import views
app_name = 'I0011'

urlpatterns = [
    path('', views.main, name='main'),
]