from django.urls import path
from P0014 import views
app_name = 'P0014'

urlpatterns = [
    path('', views.main, name='main'),

]