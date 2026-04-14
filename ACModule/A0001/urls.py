from django.urls import path
from A0001 import views
app_name = 'A0001'

urlpatterns = [
    path('', views.main, name='main'),
    path('ACCNOList/', views.ACCNOList, name='ACCNOList'),
    path('ACCNOEdit/', views.ACCNOEdit, name='ACCNOEdit'),
    path('actp/', views.actp, name='actp'),
    path('PLNO/', views.PLNO, name='PLNO'),
    path('BALNO/', views.BALNO, name='BALNO'),
    path('Saveit/', views.Saveit, name='Saveit'),
    
]