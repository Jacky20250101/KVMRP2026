from django.urls import path,include
app_name = 'Purchase'

urlpatterns = [
    path('B0001/', include('B0001.urls', namespace='B0001')),
    path('B0002/', include('B0002.urls', namespace='B0002')),
    path('B0003/', include('B0003.urls', namespace='B0003')),
    path('B0004/', include('B0004.urls', namespace='B0004')),
    path('B0005/', include('B0005.urls', namespace='B0005')),
    path('B0006/', include('B0006.urls', namespace='B0006')),
    path('B0007/', include('B0007.urls', namespace='B0007')),
]