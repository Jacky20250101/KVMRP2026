from django.shortcuts import render,HttpResponse
from django.http import JsonResponse
import json,threading,time,datetime
import numpy as np
import pandas as pd

from main.views import user_require
from I0006 import model

# Create your views here.

programName = 'I0006'

#網站入口
@user_require
def main(request):
    if request.method == 'GET':
        return render(request,'I0006/main.html')

def pickdata(request):
    if request.POST['en']=='Y' :
        ls = model.Ypickdata(request.POST['en'],request.POST['date'],request.POST['status'])
    else :
        ls = model.pickdata(request.POST['en'],request.POST['date'],request.POST['status'])
    
    return JsonResponse(ls, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

def Pick_De(request):
    pickdata = json.loads(request.POST['pickdata'])
    for row in pickdata:
        model.Pick_De(row['ISEQ'],row['BARCODE'])
    time.sleep(1)
    return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')