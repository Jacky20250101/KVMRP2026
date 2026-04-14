from django.urls import path
from S0015 import views
app_name = 'S0015'

urlpatterns = [
    path('', views.main, name='main'),
    path('shippingData/', views.shippingData, name='shippingData'),
    path('shipline/', views.shipline, name='shipline'),
    path('download/', views.download, name='download'),
    path('download1/', views.download1, name='download1'),
    path('SaveData/', views.SaveData, name='SaveData'),
    path('CountData/', views.CountData, name='CountData'),
]