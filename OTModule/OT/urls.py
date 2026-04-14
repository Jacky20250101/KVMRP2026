from django.urls import path,include
app_name = 'OT'

urlpatterns = [
    path('S0000/', include('S0000.urls', namespace='S0000')),
    path('S0001/', include('S0001.urls', namespace='S0001')),
    path('S0002/', include('S0002.urls', namespace='S0002')),
    path('S0003/', include('S0003.urls', namespace='S0003')),
    path('S0004/', include('S0004.urls', namespace='S0004')),
    path('S0005/', include('S0005.urls', namespace='S0005')),
    
]