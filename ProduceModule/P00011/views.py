from django.shortcuts import render

from main.views import user_require

# Create your views here.

programName = 'P00011'

#網站入口
@user_require
def main(request):
    if request.method == 'GET':
        return render(request,'P00011/main.html')