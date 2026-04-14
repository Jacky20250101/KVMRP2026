from django.urls import path
from S0006 import views
app_name = 'S0006'

urlpatterns = [
    path('', views.main, name='main'),
    path('shippingData/', views.shippingData, name='shippingData'),
    path('shippingUp/', views.shippingUp, name='shippingUp'),
]