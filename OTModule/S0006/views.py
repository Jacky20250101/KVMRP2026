from django.shortcuts import render,HttpResponse
from django.http import JsonResponse
import json,threading

from main.views import user_require
from S0006 import model
from model import KR_SMfactor

# Create your views here.
#網站入口
@user_require
def main(request):
    if request.method == 'GET':
        return render(request,'S0006/main.html')

def shippingData(request):
    if request.POST['en'] == '':
        return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    sm = KR_SMfactor.SMfactor()
    sm.barcode_en = request.POST['en']
    smdata = sm.get_en()[0]
    ls = model.shippingData(smdata['SM_no'],request.POST['date'])
    return JsonResponse(ls, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

def shippingUp(request):
    shipping = json.loads(request.POST['shipping'])
    ls = str()
    for row in shipping:
        ls += "'" + row['SAGOOD_no'] + "'" + ","
    ls = ls[:-1]
    model.shippingUp(ls)
    return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')