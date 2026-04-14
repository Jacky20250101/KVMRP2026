from django.urls import path
from BA002 import views
app_name = 'BA002'

urlpatterns = [
    path('', views.main, name='main'),
    path('unitList/', views.unitList, name='unitList'),
    path('Saveit/', views.Saveit, name='Saveit'),
    #path('aacrptzci/', views.aacrptzci, name='aacrptzci'),

    #path('ACNO/', views.ACNO, name='ACNO'),
    #path('barcodedata/', views.barcodedata, name='barcodedata'),
    #path('workOrder_s/', views.workOrder_s, name='workOrder_s'),
]