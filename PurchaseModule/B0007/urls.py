from django.urls import path
from B0007 import views
app_name = 'B0007'

urlpatterns = [
    path('', views.main, name='main'),
    path('produceCode/', views.produceCode, name='produceCode'),
    path('download/', views.download, name='download'),
    path('Saveit/', views.Saveit, name='Saveit'),
]