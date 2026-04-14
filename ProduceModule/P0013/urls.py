from django.urls import path
from P0013 import views
app_name = 'P0013'

urlpatterns = [
    path('', views.main, name='main'),

]