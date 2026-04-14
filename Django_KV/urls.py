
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
from DBConnect import DBComector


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
    path('AC/', include('AC.urls', namespace='AC')),
    path('BA/', include('BA.urls', namespace='BA')),
    path('SYS/', include('SYS.urls', namespace='SYS')),
    path('OT/', include('OT.urls', namespace='OT')),
    path('HR/', include('HR.urls', namespace='HR')),
    path('Report/', include('Report.urls', namespace='Report')),
]

sql = f"""
        select moduno,modudesc from dbo.asymod1 where django='Y'
    
    
pathlist = DBComector.executeQuery('KV', sql)
    
for item in pathlist:
    #t1 = path(item['moduno'],include(item['moduno']+'.urls'),namespace=item['moduno']) )
    moduno = item['moduno'] 
    urlpatterns.append(
        path(moduno + '/', include(moduno + '.urls'), namespace=moduno)
    )
    #urlpatterns.
"""

    