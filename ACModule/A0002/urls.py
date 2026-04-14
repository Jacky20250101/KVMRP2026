from django.urls import path
from A0002 import views
app_name = 'A0002'

urlpatterns = [
    path('', views.main, name='main'),
    path('TBIDList/', views.TBIDList, name='TBIDList'),
    path('PickMin/', views.PickMin, name='PickMin'),
    path('PickDetail/', views.PickDetail, name='PickDetail'),
    path('SaveDetail/', views.SaveDetail, name='SaveDetail'),
    #path('aacrptzci/', views.aacrptzci, name='aacrptzci'),

    #path('ACNO/', views.ACNO, name='ACNO'),
    #path('barcodedata/', views.barcodedata, name='barcodedata'),
    #path('workOrder_s/', views.workOrder_s, name='workOrder_s'),
]