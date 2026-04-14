from django.urls import path
from M0008 import views
app_name = 'M0008'

urlpatterns = [
    path('', views.main, name='main'),
    path('produceCode/', views.produceCode, name='produceCode'),
    path('produceQuery/', views.produceQuery, name='produceQuery'),
    path('SaveData/', views.SaveData, name='SaveData'),
    path('download/', views.download, name='download'),
]