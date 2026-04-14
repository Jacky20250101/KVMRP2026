from django.urls import path
from S0016 import views
app_name = 'S0016'

urlpatterns = [
    path('', views.main, name='main'),
    path('QuoteData/', views.QuoteData, name='QuoteData'),
    path('PriceData/', views.PriceData, name='PriceData'),
    path('download/', views.download, name='download'),
    
]