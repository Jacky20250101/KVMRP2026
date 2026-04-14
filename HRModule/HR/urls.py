from django.urls import path,include
app_name = 'HR'

urlpatterns = [
    
    path('H0001/', include('H0001.urls', namespace='H0001')),
    path('H0002/', include('H0002.urls', namespace='H0002')),
    path('H0003/', include('H0003.urls', namespace='H0003')),
    path('B0004/', include('B0004.urls', namespace='B0004')),
    path('B0005/', include('B0005.urls', namespace='B0005')),

]