from django.urls import path
from I00031 import views
app_name = 'I00031'

urlpatterns = [
    path('', views.main, name='main'),
    path('pickdata/', views.pickdata, name='pickdata'),
    path('pdadata/', views.pdadata, name='pdadata'),
    path('PickDate_s/', views.PickDate_s, name='PickDate_s'),
    path('exit/', views.exit, name='exit'),
    path('checkPick/', views.checkPick, name='checkPick'),
    path('PickLabel/', views.PickLabel, name='PickLabel'),
    path('PickOGB/', views.PickOGB, name='PickOGB'),
]