from django.urls import path
from I0007 import views
app_name = 'I0007'

urlpatterns = [
    path('', views.main, name='main'),
]