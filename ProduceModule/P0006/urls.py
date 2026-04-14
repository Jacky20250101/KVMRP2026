from django.urls import path
from P0006 import views
app_name = 'P0006'

urlpatterns = [
    path('', views.main, name='main'),
]