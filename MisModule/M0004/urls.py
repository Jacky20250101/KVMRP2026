from django.urls import path
from M0004 import views
app_name = 'M0004'

urlpatterns = [
    path('', views.main, name='main'),
]