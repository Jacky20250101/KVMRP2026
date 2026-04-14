from django.urls import path
from SY002 import views
app_name = 'SY002'

urlpatterns = [
    path('', views.main, name='main'),
    path('asyuserrgt/', views.asyuserrgt, name='asyuserrgt'),
    path('Saveit/', views.Saveit, name='Saveit'),
    #path('aacrptzci/', views.aacrptzci, name='aacrptzci'),
    #path('PickDetail/', views.PickDetail, name='PickDetail'),
    #path('ACNO/', views.ACNO, name='ACNO'),
    #path('barcodedata/', views.barcodedata, name='barcodedata'),
    #path('workOrder_s/', views.workOrder_s, name='workOrder_s'),
]