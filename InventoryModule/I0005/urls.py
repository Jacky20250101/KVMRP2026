from django.urls import path
from I0005 import views
app_name = 'I0005'

urlpatterns = [
    path('', views.main, name='main'),
    path('pickdata/', views.pickdata, name='pickdata'),
    path('recovery/', views.recovery, name='recovery'),
]