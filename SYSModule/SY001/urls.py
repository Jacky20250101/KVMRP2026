from django.urls import path
from SY001 import views
app_name = 'SY001'

urlpatterns = [
    path('', views.main, name='main'),
    #path('userdetail/', views.userdetail, name='userdetail'),
    path('UserList/', views.UserList, name='UserList'),
    path('Useredit/', views.Useredit, name='Useredit'),
    path('Saveit/', views.Saveit, name='Saveit'),
]