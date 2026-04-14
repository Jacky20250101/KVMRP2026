from django.shortcuts import render,HttpResponse
from django.http import JsonResponse
import json,threading
import logging, datetime

from main.views import user_require
from model import WS_Product,WS_WorkSheetProduct
# Create your views here.

programName = 'API'
log_filename = 'APIScan-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\python\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')
                        
#網站入口
@user_require
def main(request):
    if request.method == 'GET':
        return render(request,'P0003/main.html')

def barcodedata(request):
    logging.info( 'barcodedata')
    wsP = WS_Product.Product()
    dict_q = wsP.get()
    return JsonResponse(dict_q,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
    
def barcodedataWT(request):
    logging.info( 'barcodedataWT')
    wsP = WS_Product.Product()
    dict_q = wsP.getWT()
    return JsonResponse(dict_q,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')

def workOrder_s(request):
    if request.POST.get('PN') == None:
        return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    wsWP = WS_WorkSheetProduct.WorkSheetProduct()
    wsWP.PN = request.POST.get('PN')
    wsWP.PackageCode = request.POST.get('PackageCode')
    dict_q = wsWP.get_PN()
    return JsonResponse(dict_q, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')