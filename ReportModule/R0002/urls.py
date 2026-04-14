from django.urls import path
from R0002 import views
app_name = 'R0002'

urlpatterns = [
    path('', views.main, name='main'),
]