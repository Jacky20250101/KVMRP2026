from django.urls import path
from B0006 import views
app_name = 'B0006'

urlpatterns = [
    path('', views.main, name='main'),
    path('data/', views.data, name='data'),
    path('upData/', views.upData, name='upData'),
]