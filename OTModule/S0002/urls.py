from django.urls import path
from S0002 import views
app_name = 'S0002'

urlpatterns = [
    path('', views.main, name='main'),
    path('PUEdit/', views.PUEdit, name='PUEdit'),
    path('trademode/', views.trademode, name='trademode'),
    path('seltaxcode/', views.seltaxcode, name='seltaxcode'),
    path('selcurcode/', views.selcurcode, name='selcurcode'),
    path('DIV/', views.DIV, name='DIV'),
    path('Getfant/', views.Getfant, name='Getfant'),
    path('data/', views.data, name='data'),
    path('upData/', views.upData, name='upData'),
    path('SaveData/', views.SaveData, name='SaveData'),
    path('odquothlist/', views.odquothlist, name='odquothlist'),
    path('odquoti/', views.odquoti, name='odquoti'),
    path('odquoth/', views.odquoth, name='odquoth'),
    path('areainfo/', views.areainfo, name='areainfo'),
    path('showReport/', views.showReport, name='showReport'),
    
    
]