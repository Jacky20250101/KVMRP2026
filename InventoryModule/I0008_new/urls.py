from django.urls import path
from I0008 import views
app_name = 'I0008'

urlpatterns = [
    path('', views.main, name='main'),
    path('StockQuery/', views.StockQuery, name='StockQuery'),
    path('download/', views.download, name='download'),
    
    
]