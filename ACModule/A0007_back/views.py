from django.shortcuts import render,HttpResponse
from django.http import JsonResponse
import json,threading
import logging, datetime
from main.views import user_require
from A0007 import model


# Create your views here.
programName = 'API'
log_filename = 'APIScan-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='C:\\Logs\\python\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')
                        
#網站入口
@user_require
def main(request):
    if request.method == 'GET':
        return render(request,'A0007.html')

def produceCode(request):
    if not request.POST['en']:
        return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    #if request.POST['en']=='I' or  request.POST['en']=='N' :
    #    en ='C06'
    #    if request.POST['en']=='N':
    #        en ='N06'
    #    ls = model.produceList(en,request.POST['date'],request.POST['status'],request.POST['radio'])
    #    return JsonResponse(ls, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    #else :
    #logging.info('----------en-----')
    #logging.info(request.POST.get('barcode')) 
    # N 永康非Cas  I 永康CAS 2022/03/31 後就沒區分
    if request.POST['en']=='I' or  request.POST['en']=='N' :
        ls = model.NproduceCode(request.POST['en'],request.POST['date'],request.POST['status'],request.POST['radio'])
    else :
        ls = model.produceCode(request.POST['en'],request.POST['date'],request.POST['status'],request.POST['radio'])
        
    return JsonResponse(ls, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

    
    #ls = model.produceCode(request.POST['en'],request.POST['date'],request.POST['status'],request.POST['radio'],request.user)
    #return JsonResponse(ls, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    
#def EntryStock1(request):
    #if request.POST.get('barcode') is None:
 #   logging.info('barcodedata')
 #   logging.info(request.POST.get('barcode'))    
 #   return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    
def EntryStock(request):
    
    logging.info('barcodedata')
    logging.info(request.POST.get('barcode'))   
    if not request.POST.get('barcode') or request.POST.get('barcode')=='' :
        return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8') 
    
    barcode = request.POST.get('barcode')
    url = "http://192.168.66.172:9000/api/EntryStock/BarocdeEntry"
    Post_data = {
        'Barcode': barcode,
    }
    headers = {'content-type': 'application/json','Accept':'application/json'}
    #使用headers添加報頭
    try:
        r = requests.post(url,headers = headers,data=json.dumps(Post_data))
        list1 = json.loads(r.text)
        logging.info(list1)   
        return JsonResponse(list1, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')    
        
    except Exception as e:
        logging.info(e)
    