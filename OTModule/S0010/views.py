from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from main.views import user_require

# Create your views here.

programName = 'S0010'

#網站入口
@user_require
def main(request):
    if request.method == 'GET':
        return render(request,'S0010/main.html')
