from django.urls import path
from I0006 import views
app_name = 'I0006'

urlpatterns = [
    path('', views.main, name='main'),
    path('pickdata/', views.pickdata, name='pickdata'),
    path('Pick_De/', views.Pick_De, name='Pick_De'),
]