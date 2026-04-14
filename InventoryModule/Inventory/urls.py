from django.urls import path,include
app_name = 'Inventory'

urlpatterns = [
    path('I0001/', include('I0001.urls', namespace='I0001')),
    path('I0002/', include('I0002.urls', namespace='I0002')),
    path('I0003/', include('I0003.urls', namespace='I0003')),
    path('I00031/', include('I00031.urls', namespace='I00031')),
    path('I0004/', include('I0004.urls', namespace='I0004')),
    path('I0005/', include('I0005.urls', namespace='I0005')),
    path('I0006/', include('I0006.urls', namespace='I0006')),
    path('I0007/', include('I0007.urls', namespace='I0007')),
    path('I0008/', include('I0008.urls', namespace='I0008')),
    path('I0009/', include('I0009.urls', namespace='I0009')),
    path('I0010/', include('I0010.urls', namespace='I0010')),
    path('I0011/', include('I0011.urls', namespace='I0011')),
    path('I0012/', include('I0012.urls', namespace='I0012')),
    path('I0014/', include('I0014.urls', namespace='I0014')),
]