from django.urls import path,include
app_name = 'SYS'

urlpatterns = [
    path('SY001/', include('SY001.urls', namespace='SY001')),
    path('SY002/', include('SY002.urls', namespace='SY002')),
    path('SY003/', include('SY003.urls', namespace='SY003')),
    

]