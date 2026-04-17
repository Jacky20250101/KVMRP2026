from django.urls import path,include
app_name = 'AC'

urlpatterns = [
    path('A0001/', include('A0001.urls', namespace='A0001')),
    path('A0002/', include('A0002.urls', namespace='A0002')),
    path('A0003/', include('A0003.urls', namespace='A0003')),
    path('A0004/', include('A0004.urls', namespace='A0004')),
    path('A0005/', include('A0005.urls', namespace='A0005')),
    path('A0006/', include('A0006.urls', namespace='A0006')),
    path('A0007/', include('A0007.urls', namespace='A0007')),
    path('A0008/', include('A0008.urls', namespace='A0008')),
    path('A0009/', include('A0009.urls', namespace='A0009')),

]