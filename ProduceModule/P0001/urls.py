from django.urls import path
from P0001 import views
app_name = 'P0001'

urlpatterns = [
    path('', views.main, name='main'),
    path('produce/', views.produce, name='produce'),
    path('orderInformation/', views.orderInformation, name='orderInformation'),
    path('orderInfo/', views.orderInfo, name='orderInfo'),
]