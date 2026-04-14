from django.shortcuts import render,HttpResponse
from django.http import JsonResponse
import json,threading
import logging
import time, datetime
from main.views import user_require
from model import WS_Product,WS_WorkSheetProduct
from SY003 import model
from model.Common import Common
from itertools import groupby
from operator import itemgetter
from urllib.parse import unquote
# Create your views here.

log_filename = 'APIScan-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\Test\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')
                        
#網站入口
@user_require
def main(request):
    logging.info('-----main-------' +str(request.method))

    if request.method == 'GET':
        #return render(request,'P0003/main.html')
        #userlists = ["ho105","w2612901","jaylee","wendylin"]
        userrgt = request.session.get('user_permissions', [])

        grouped_data = {
            key: list(items)
            for key, items in groupby(userrgt, key=itemgetter('moduno', 'modudesc'))
        }
        menustr = Common.getmenu(grouped_data)

        return render(request, 'asyuserlist.html', {"menustr": menustr})


def Saveit(request):
    logging.info('-----Saveit-------' )
    if request.method == 'POST':
        encoded_data = request.POST.get('data')
       # 解碼資料
        decoded_data = unquote(encoded_data)

        # 將 JSON 字串轉換為 Python 物件
        obj = json.loads(decoded_data)

        userno = request.POST.get('userid', None)
        # data = json.loads(request.body.decode('utf-8'))  # 解析 JSON
        logging.info(obj)

        ls = model.asyuserrgt(userno)

    return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
def asyuser(request):
    return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
def asyuserrgt(request):
    logging.info('-----asyuserrgt-------' + str(request.method))
    if request.method == 'POST':
        userno = request.POST.get('userno', None)
        #data = json.loads(request.body.decode('utf-8'))  # 解析 JSON
        logging.info(userno)

        ls = model.asyuserrgt(userno)

                
    return JsonResponse(ls,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
    
