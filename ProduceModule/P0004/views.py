from django.shortcuts import render,HttpResponse
from django.http import JsonResponse
import json,threading
import logging, datetime

from main.views import user_require
from P0004 import model


programName = 'API'
log_filename = 'APIScan-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\Python\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')
                        

#網站入口
@user_require
def main(request):
    if request.method == 'GET':
        return render(request,'P0004/main.html')


def produceCode(request):
    # N 永康非Cas  I 永康CAS 2022/03/31 後就沒區分
    #if request.POST['en']=='I' or  request.POST['en']=='N' :
    #    ls = model.NproduceCode(request.POST['en'],request.POST['date'],request.POST['status'],request.POST['radio'])
    #else :
    en = request.POST.get('en', None)
    logging.info('------produceCode--------')
    if(en=="I" or en=="N"):
        en = "'I','N'"
    else:
        en = "'"+en+"'"
    if en !="F":
        ls = model.produceCode(en,request.POST['date'],request.POST['status'],request.POST['radio'])
    else:
        ls = model.produceFS(request.POST['en'],request.POST['date'],request.POST['status'],request.POST['radio'])
        
    return JsonResponse(ls, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
