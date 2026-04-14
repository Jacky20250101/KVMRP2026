from django.urls import path
from I0012 import views
app_name = 'I0012'

urlpatterns = [
    path('', views.main, name='main'),

]