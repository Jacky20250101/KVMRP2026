from django.urls import path
from S0012 import views
app_name = 'S0012'

urlpatterns = [
    path('', views.main, name='main'),
    path('produceCode/', views.produceCode, name='produceCode'),
    path('produceQuery/', views.produceQuery, name='produceQuery'),
    path('enterTT/', views.enterTT, name='enterTT'),
    path('download/', views.download, name='download'),
]