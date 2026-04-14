from django.urls import path
from I0001 import views
app_name = 'I0001'

urlpatterns = [
    path('', views.main, name='main'),
    path('producsel/', views.producsel,name='producsel'),
    path('producdel/', views.producdel,name='producdel'),
]