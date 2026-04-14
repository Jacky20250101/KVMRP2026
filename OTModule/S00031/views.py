from django.shortcuts import render

from main.views import user_require

# Create your views here.

programName = 'S00031'

#網站入口
@user_require
def main(request):
    if request.method == 'GET':
        return render(request,'S00031/main.html')