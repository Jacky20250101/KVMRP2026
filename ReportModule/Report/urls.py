from django.urls import path,include
app_name = 'Report'

urlpatterns = [
    path('R0001/', include('R0001.urls', namespace='R0001')),
    path('R0002/', include('R0002.urls', namespace='R0002')),
]