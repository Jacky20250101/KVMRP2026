from django.urls import path
from P0015 import views
app_name = 'P0015'

urlpatterns = [
    path('', views.main, name='main'),
    path('updtime/', views.updtime, name='updtime'),
    path('getBarcode/', views.getBarcode, name='getBarcode'),
    path('download/', views.download, name='download'),
    path('CATdownload/', views.CATdownload, name='CATdownload'),
    
    
]