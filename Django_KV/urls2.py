"""Django_KV URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('main.urls', namespace='main')),
    path('main/', include('main.urls', namespace='main')),
    path('API/', include('API.urls', namespace='API')),
    path('KV0001/', include('KV0001.urls', namespace='KV0001')),
    path('KV0002/', include('KV0002.urls', namespace='KV0002')),
    path('KV0003/', include('KV0003.urls', namespace='KV0003')),
    path('KV0004/', include('KV0004.urls', namespace='KV0004')),
    path('account/', include('account.urls',namespace='account')),
    path('Produce/', include('Produce.urls', namespace='Produce')),
    path('Purchase/', include('Purchase.urls', namespace='Purchase')),
    path('Inventory/', include('Inventory.urls', namespace='Inventory')),
    path('Sell/', include('Sell.urls', namespace='Sell')),
    path('Report/', include('Report.urls', namespace='Report')),
]
