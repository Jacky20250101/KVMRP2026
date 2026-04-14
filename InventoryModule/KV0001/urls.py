from django.urls import path
from KV0001 import views

app_name = 'KV0001'

urlpatterns = [
    path('',views.main,name='main'),
    path('Q_SMfactor/', views.Q_SMfactor, name='Q_SMfactor'),
    path('Q_ITFILE_D_G/', views.Q_ITFILE_D_G, name='Q_ITFILE_D_G'),
    path('Q_ITFILE_D_S/', views.Q_ITFILE_D_S, name='Q_ITFILE_D_S'),
    path('U_SMbarcode01/', views.U_SMbarcode01, name='U_SMbarcode01')
]