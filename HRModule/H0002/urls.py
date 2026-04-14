from django.urls import path
from H0002 import views
app_name = 'H0002'

urlpatterns = [
    path('', views.main, name='main'),
    path('PROD/', views.PROD, name='PROD'),
    path('PRODDOCU/', views.PRODDOCU, name='PRODDOCU'),
    path('Saveit/', views.Saveit, name='Saveit'),
    path('depts/', views.depts, name='depts'),
]