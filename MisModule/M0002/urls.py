from django.urls import path
from M0002 import views
app_name = 'M0002'

urlpatterns = [
    path('', views.main, name='main'),
]