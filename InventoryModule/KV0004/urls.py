from django.urls import path
from KV0004 import views

app_name = 'KV0004'

urlpatterns = [
    path('', views.main, name = 'main'),
    path('warehose/', views.warehose, name= 'warehose'),
    path('warehose_s/', views.warehose_s, name= 'warehose_s'),
    path('warehoseRevision/', views.warehoseRevision, name= 'warehoseRevision'),
    path('warehoseRevision_s/', views.warehoseRevision_s, name= 'warehoseRevision_s'),
]