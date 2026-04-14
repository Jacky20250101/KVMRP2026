from django.shortcuts import render,HttpResponse
from django.http import JsonResponse
from main.views import user_require

from B0006 import model
# Create your views here.

programName = 'B0006'

#網站入口
@user_require
def main(request):
    if request.method == 'GET':
        return render(request,'B0006/main.html')

def data(request):
    dict_db = model.data()
    return JsonResponse(dict_db, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

def upData(request):
    model.upData(request.POST['id'],request.POST['Vtypevalue'],request.user)
    return HttpResponse(1)