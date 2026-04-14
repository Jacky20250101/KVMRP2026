from django.urls import path
from I0010 import views
app_name = 'I0010'

urlpatterns = [
    path('', views.main, name='main'),
]