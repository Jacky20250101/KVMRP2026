from django.urls import path
from I0004 import views
app_name = 'I0004'

urlpatterns = [
    path('', views.main, name='main'),
    path('producsel/', views.producsel, name='producsel'),
    path('pickdata/', views.pickdata, name='pickdata'),
    path('pickAdd/', views.pickAdd, name='pickAdd')
]