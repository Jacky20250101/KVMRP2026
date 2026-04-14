from django.shortcuts import render, HttpResponse
from django.http import JsonResponse
import json, threading, time, datetime
import numpy as np
import pandas as pd
import logging
import requests


from main.views import user_require
from P0009 import model

# Create your views here.

programName = 'python'
log_filename = 'python-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')


#網站入口
@user_require
def main(request):
    if request.method == 'GET':
        return render(request,'P0009/main.html')


def produceCode(request):
    ls = model.produceCode(request.POST['en'],request.POST['date'],request.POST['status'],request.POST['radio'])
    return JsonResponse(ls, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

def produceQuery(request):
    
    if request.POST['en']=='' or request.POST['date']=='' :
        return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8') 
    
    en = request.POST['en']
    proddate = request.POST['date']
    wordorder = request.POST['wordorder']
    pn = request.POST['pn']
    pname = request.POST['pname']
    cerf = request.POST['cerf']
    url = "http://192.168.66.172:9010/API/BarcodeInfo/GetBarocde"
    Post_data = {
        'Date': proddate,
        'behno': en,
        'PN': pn ,
        'PName': pname,
        'WorkNO': wordorder, 
        'Cerf': cerf, 
        'OrderBy':'Cerf',
    }
    headers = {'content-type': 'application/json','Accept':'application/json'}
    #使用headers添加報頭
    try:
        r = requests.post(url,headers = headers,data=json.dumps(Post_data))
        list1 = json.loads(r.text)
        return JsonResponse(list1, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')    
        
    except Exception as e:
        logging.info(e)
    
    
    
