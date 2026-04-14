from django.urls import path
from H0003 import views
app_name = 'H0003'

urlpatterns = [
    path('', views.main, name='main'),
    path('PROD/', views.PROD, name='PROD'),
    path('PRODDOCU/', views.PRODDOCU, name='PRODDOCU'),
    path('Saveit/', views.Saveit, name='Saveit'),
    path('parttype/', views.parttype, name='parttype'),
]