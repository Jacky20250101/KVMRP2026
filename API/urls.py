from django.urls import path
from API import views

app_name = 'API'

urlpatterns = [
    path('test/',views.test,name='test'),
    path('login/', views.login, name='login'),
    path('apiurl/', views.apiurl, name='apiurl'),
    path('getip/', views.getip, name='getip'),
    path('pickList/', views.pickList, name='pickList'),
    path('pickListcas/', views.pickListcas, name='pickListcas'),
    path('insertBarcode/', views.insertBarcode, name='insertBarcode'),
    path('SC_User/', views.SC_User, name='SC_User'),
    path('USC_User/', views.USC_User, name='USC_User'),
    path('Factor/', views.Factor, name='Factor'),
    path('UFactor/', views.UFactor, name='UFactor'),
    path('Pbarcode/', views.Pbarcode, name='Pbarcode'),
    path('Savecommon/', views.Savecommon, name='Savecommon'),
    path('getacno/', views.getacno, name='getacno'),
    path('getpjname/', views.getpjname, name='getpjname'),
    
]