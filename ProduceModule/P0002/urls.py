from django.urls import path
from P0002 import views
app_name = 'P0002'

urlpatterns = [
    path('', views.main, name='main'),
    path('workOrder/', views.workOrder, name='workOrder'),
    path('workOrder_s/', views.workOrder_s, name='workOrder_s'),
]