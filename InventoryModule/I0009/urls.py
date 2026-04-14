from django.urls import path
from I0009 import views
app_name = 'I0009'

urlpatterns = [
    path('', views.main, name='main'),
]