from django.urls import path,include
app_name = 'Mis'

urlpatterns = [
    path('M0001/', include('M0001.urls', namespace='M0001')),
    path('M0002/', include('M0002.urls', namespace='M0002')),
    path('M0003/', include('M0003.urls', namespace='M0003')),
    path('M0004/', include('M0004.urls', namespace='M0004')),
    path('M0005/', include('M0005.urls', namespace='M0005')),
    path('M0006/', include('M0006.urls', namespace='M0006')),
    path('M0007/', include('M0007.urls', namespace='M0007')),
    path('M0008/', include('M0008.urls', namespace='M0008')),
    #path('I0003/', include('I0003.urls', namespace='I0003')),
    #path('I00031/', include('I00031.urls', namespace='I00031')),
    #path('I0004/', include('I0004.urls', namespace='I0004')),
    #path('I0005/', include('I0005.urls', namespace='I0005')),
    #path('I0006/', include('I0006.urls', namespace='I0006')),
    #path('I0007/', include('I0007.urls', namespace='I0007')),
    #path('I0008/', include('I0008.urls', namespace='I0008')),
]