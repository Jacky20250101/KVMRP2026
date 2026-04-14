from django.urls import path
from I0003 import views
app_name = 'I0003'

urlpatterns = [
    path('', views.main, name='main'),
    path('pickdata/', views.pickdata, name='pickdata'),
    path('PickDate_s/', views.PickDate_s, name='PickDate_s'),
    path('exit/', views.exit, name='exit'),
    path('checkPick/', views.checkPick, name='checkPick'),
]