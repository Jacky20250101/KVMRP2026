from django.shortcuts import render

from main.views import user_require

# Create your views here.

programName = 'P0012'

#網站入口
@user_require
def main(request):
    if request.method == 'GET':
        #user= request.user
        #url = 'P0012/main.html?user=' + user
        return render(request,'P0012/main.html')