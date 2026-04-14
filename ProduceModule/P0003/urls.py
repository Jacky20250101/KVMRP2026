from django.urls import path
from P0003 import views
app_name = 'P0003'

urlpatterns = [
    path('', views.main, name='main'),
    path('barcodedata/', views.barcodedata, name='barcodedata'),
    path('barcodedataWT/', views.barcodedataWT, name='barcodedataWT'),
    path('workOrder_s/', views.workOrder_s, name='workOrder_s'),
]