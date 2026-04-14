from django.urls import path
from M0006 import views
app_name = 'M0006'

urlpatterns = [
    path('', views.main, name='main'),
    path('produceCode/', views.produceCode, name='produceCode'),
    path('produceQuery/', views.produceQuery, name='produceQuery'),
    path('SaveData/', views.SaveData, name='SaveData'),
    path('download/', views.download, name='download'),
]