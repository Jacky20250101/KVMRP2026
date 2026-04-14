from django.urls import path
from KV0002 import views

app_name = 'KV0002'

urlpatterns = [
    path('', views.main, name = 'main'),
    path('Q_workOrder/', views.Q_workOrder, name = 'Q_workOrder'),
    path('Q_BOM/', views.Q_BOM, name = 'Q_BOM'),
    path('I_sfu/', views.I_sfu, name = 'I_sfu'),
    path('ISFU/', views.ISFU, name = 'ISFU'),
]