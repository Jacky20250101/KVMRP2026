from django.urls import path
from R0001 import views
app_name = 'R0001'

urlpatterns = [
    path('', views.main, name='main'),
]