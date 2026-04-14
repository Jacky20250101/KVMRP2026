from django.shortcuts import render, HttpResponse
from django.http import JsonResponse
import json, threading, time, datetime
import numpy as np
import pandas as pd
import logging
import requests


from main.views import user_require
from M0001 import model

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
        return render(request,'M0001/main.html')


def produceCode(request):
    ls = model.produceCode(request.POST['en'],request.POST['date'],request.POST['status'],request.POST['radio'])
    return JsonResponse(ls, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

def produceQuery(request):
    if request.POST.get('en') == '':
        return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    en = request.POST['en']
    proddate = request.POST['date']
    IP = request.POST['IP']
    pn = request.POST['pn']
    
    ls = model.GetLabels(en,proddate)
    logging.info(ls)
    return JsonResponse(ls, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    
    url = "http://192.168.31.102:9000/API/BarcodeInfo/GetWeighRecord/"

    Post_data = {
        'Date': proddate,
        'behno': en,
        'PN': pn ,
        'IP': IP, 
        
    }
    headers = {'content-type': 'application/json','Accept':'application/json'}
    #使用headers添加報頭
    try:
        r = requests.post(url,headers = headers,data=json.dumps(Post_data))
        list1 = json.loads(r.text)
        return JsonResponse(list1, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')    
        
    except Exception as e:
        logging.info(e)
    
    
    
