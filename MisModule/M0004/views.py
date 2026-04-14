from django.shortcuts import render

from main.views import user_require

# Create your views here.

programName = 'M0004'

#網站入口
@user_require
def main(request):
    if request.method == 'GET':
        return render(request,'M0004/main.html')