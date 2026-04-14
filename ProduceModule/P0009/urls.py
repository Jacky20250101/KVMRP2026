from django.urls import path
from P0009 import views
app_name = 'P0009'

urlpatterns = [
    path('', views.main, name='main'),
    path('produceCode/', views.produceCode, name='produceCode'),
    path('produceQuery/', views.produceQuery, name='produceQuery'),
]