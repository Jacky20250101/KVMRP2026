from django.urls import path
from S00031 import views
app_name = 'S00031'

urlpatterns = [
    path('', views.main, name='main'),
]