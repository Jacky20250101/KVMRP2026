from django.urls import path
from I0002 import views
app_name = 'I0002'

urlpatterns = [
    path('', views.main, name='main'),
    path('barcodeDelData/', views.barcodeDelData, name='barcodeDelData'),
    path('barcodeReDel/', views.barcodeReDel, name='barcodeReDel'),
]