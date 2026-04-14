from django.shortcuts import render

from main.views import user_require

# Create your views here.

programName = 'R0002'

#網站入口
@user_require
def main(request):
    if request.method == 'GET':
        return render(request,'R0002/main.html')
