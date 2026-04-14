from django.shortcuts import render,HttpResponse
from django.http import JsonResponse
import json,threading
import logging
import time, datetime
from main.views import user_require
from model import WS_Product,WS_WorkSheetProduct
from BA002 import model
from model.Common import Common
from itertools import groupby
from operator import itemgetter
# Create your views here.

log_filename = 'APIScan-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\Test\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')
                        
#網站入口
@user_require
def main(request):
    logging.info('-----B0002main-------' +str(request.method))

    if request.method == 'GET':
    
        userrgt = request.session.get('user_permissions', [])
        #userrgt.sort(key=itemgetter('moduno', 'modudesc'))

        # **使用 groupby() 進行分組**
        grouped_data = {
            key: list(items)
            for key, items in groupby(userrgt, key=itemgetter('moduno', 'modudesc'))
        }
        menustr=""
        menustr = Common.getmenu(grouped_data)
        return render(request,'BA002.html',{"menustr": menustr})

        
def Saveit(request):
    if request.method == 'POST':
        unitno = request.POST.get('unitno',None)
        unitdesc = request.POST.get('unitdesc',None)
        mode = request.POST.get('mode', None)

        sqllist = []

        if mode=="1":
            Updsql =f"""update dbo.abaunit set unitdesc='{unitdesc}'  where unitno='{unitno}' """
        else:
            Updsql = f"""Insert dbo.abaunit(unitno,unitdesc) 
            values('{unitno}','{unitdesc}') """

        if len(Updsql)>0:
            logging.info(Updsql)
            #model.up_SQL(Updsql)
                
    return JsonResponse('',safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
    
def unitList(request):
    logging.info('-------TBIDList----------')
    if request.method == 'POST':
        tbidlist = model.unitList()
        logging.info(tbidlist)
        return JsonResponse(tbidlist,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
    else:
        return JsonResponse('',safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')

