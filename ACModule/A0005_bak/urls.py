from django.urls import path
from A0005 import views
app_name = 'A0005'

urlpatterns = [
    path('', views.main, name='main'),
    path('ACCNOList/', views.ACCNOList, name='ACCNOList'),
    path('ACCNOEdit/', views.ACCNOEdit, name='ACCNOEdit'),
    path('aacrptzch/', views.aacrptzch, name='aacrptzch'),
]