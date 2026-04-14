from django.urls import path
from A0006 import views
app_name = 'A0006'

urlpatterns = [
    path('', views.main, name='main'),
    path('ACPPList/', views.ACPPList, name='ACPPList'),
    path('PickMin/', views.PickMin, name='PickMin'),
    path('Saveit/', views.Saveit, name='Saveit'),
    path('aacrptzci/', views.aacrptzci, name='aacrptzci'),
    path('PickDetail/', views.PickDetail, name='PickDetail'),
    path('ACNO/', views.ACNO, name='ACNO'),
    path('Delitem/', views.Delitem, name='Delitem'),


]