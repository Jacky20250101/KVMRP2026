from django.urls import path,include
app_name = 'Produce'

urlpatterns = [
    path('P0001/', include('P0001.urls', namespace='P0001')),
    path('P00011/', include('P00011.urls', namespace='P00011')),
    path('P0002/', include('P0002.urls', namespace='P0002')),
    path('P0003/', include('P0003.urls', namespace='P0003')),
    path('P0004/', include('P0004.urls', namespace='P0004')),
    path('P0005/', include('P0005.urls', namespace='P0005')),
    path('P0006/', include('P0006.urls', namespace='P0006')),
    path('P0007/', include('P0007.urls', namespace='P0007')),
    path('P0008/', include('P0008.urls', namespace='P0008')),
    path('P0009/', include('P0009.urls', namespace='P0009')),
    path('P0012/', include('P0012.urls', namespace='P0012')),
    path('P0013/', include('P0013.urls', namespace='P0013')),
    path('P0014/', include('P0014.urls', namespace='P0014')),
    path('P0015/', include('P0015.urls', namespace='P0015')),
]