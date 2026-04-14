from django.urls import path
from SY003 import views
app_name = 'SY003'

urlpatterns = [
    path('', views.main, name='main'),
    path('asyuser/', views.asyuser, name='asyuser'),
    path('Saveit/', views.Saveit, name='Saveit'),
    #path('aacrptzci/', views.aacrptzci, name='aacrptzci'),
    #path('PickDetail/', views.PickDetail, name='PickDetail'),
    #path('ACNO/', views.ACNO, name='ACNO'),
    #path('barcodedata/', views.barcodedata, name='barcodedata'),
    #path('workOrder_s/', views.workOrder_s, name='workOrder_s'),
]