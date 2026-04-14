from django.urls import path
from S0014 import views
app_name = 'S0014'

urlpatterns = [
    path('', views.main, name='main'),
    path('shippingData/', views.shippingData, name='shippingData'),
    path('shippingUp/', views.shippingUp, name='shippingUp'),
    path('pickAdd/', views.pickAdd, name='pickAdd'),
    path('NoshipData/', views.NoshipData, name='NoshipData'),
]