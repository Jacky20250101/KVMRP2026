from django.urls import path
from S0001 import views
app_name = 'S0001'

urlpatterns = [
    path('', views.main, name='main'),
    path('Report/', views.Report, name='Report'),
    path('ReportLab/', views.ReportLab, name='ReportLab'),
    
    
    
]