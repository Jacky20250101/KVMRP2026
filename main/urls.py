from django.urls import path
# from django.conf.urls import url
# from django.views.generic import TemplateView
from main import views


app_name = 'main'

urlpatterns = [
    path('',views.main,name='main'),
    path('getSession/', views.getSession,name='getSession'),
    path('Product_H/', views.Product_H, name='Product_H'),
    path('testPOST/', views.testPOST, name='testPOST'),
    #path('factor/',views.factor,name='factor'),
    path('comp/',views.comp,name='comp'),
    path('formno/', views.formno, name='formno'),
    path('compformno/', views.compformno, name='compformno'),
    path('getunit/', views.getunit, name='getunit'),
    path('partinfo/', views.partinfo, name='partinfo'),
]