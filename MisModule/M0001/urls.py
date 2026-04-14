from django.urls import path
from M0001 import views
app_name = 'M0001'

urlpatterns = [
    path('', views.main, name='main'),
    path('produceCode/', views.produceCode, name='produceCode'),
    path('produceQuery/', views.produceQuery, name='produceQuery'),
]