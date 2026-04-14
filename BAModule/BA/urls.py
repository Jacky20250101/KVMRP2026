from django.urls import path,include
app_name = 'BA'

urlpatterns = [
    path('BA000/', include('BA000.urls', namespace='BA000')),
    path('BA001/', include('BA001.urls', namespace='BA001')),
    path('BA002/', include('BA002.urls', namespace='BA002')),
    path('BA003/', include('BA003.urls', namespace='BA003')),
    path('BA004/', include('BA004.urls', namespace='BA004')),

]