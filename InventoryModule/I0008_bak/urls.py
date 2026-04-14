from django.urls import path
from I0008 import views
app_name = 'I0008'

urlpatterns = [
    path('', views.main, name='main'),
]