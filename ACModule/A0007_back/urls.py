from django.urls import path
from A0007 import views
app_name = 'A0007'

urlpatterns = [
    path('', views.main, name='main'),
    path('produceCode/', views.produceCode, name='produceCode'),
    path('EntryStock/', views.EntryStock, name='EntryStock'),
]