from django.urls import path
from B0002 import views
app_name = 'B0002'

urlpatterns = [
    path('', views.main, name='main'),
]