from django.urls import path
from BA004 import views
app_name = 'BA004'

urlpatterns = [
    path('', views.main, name='main'),
    path('PROD/', views.PROD, name='PROD'),
    path('PRODDOCU/', views.PRODDOCU, name='PRODDOCU'),
    path('Saveit/', views.Saveit, name='Saveit'),
    path('parttype/', views.parttype, name='parttype'),
]