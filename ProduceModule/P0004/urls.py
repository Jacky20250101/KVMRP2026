from django.urls import path
from P0004 import views
app_name = 'P0004'

urlpatterns = [
    path('', views.main, name='main'),
    path('produceCode/', views.produceCode, name='produceCode'),
]