from django.urls import path
from A0003 import views
app_name = 'A0003'

urlpatterns = [
    path('', views.main, name='main'),
    path('ACPPList/', views.ACPPList, name='ACPPList'),
    path('TBIDList/', views.TBIDList, name='TBIDList'),
    path('PickMin/', views.PickMin, name='PickMin'),
    path('aacrptzch/', views.aacrptzch, name='aacrptzch'),
    path('aacrptzci/', views.aacrptzci, name='aacrptzci'),
    path('PickDetail/', views.PickDetail, name='PickDetail'),
    path('ACNO/', views.ACNO, name='ACNO'),
    path('barcodedata/', views.barcodedata, name='barcodedata'),
    path('workOrder_s/', views.workOrder_s, name='workOrder_s'),
]