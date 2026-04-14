from django.urls import path
from KV0003 import views

app_name = 'KV0003'

urlpatterns = [
    path('', views.main, name = 'main'),
    path('getSMF/', views.getSMF, name = 'getSMF'),
    path('I_SMB/', views.I_SMB, name = 'I_SMB'),
]