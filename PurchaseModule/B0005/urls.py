from django.urls import path
from B0005 import views
app_name = 'B0005'

urlpatterns = [
    path('', views.main, name='main'),
    path('data/', views.data, name='data'),
    path('upData/', views.upData, name='upData'),
]