from django.shortcuts import render,HttpResponse
from django.http import JsonResponse
import json,threading,time

from main.views import user_require
from model import KR_SMbarcode01
from model import KR_TaskLog
from I0001 import model
import logging, datetime
# Create your views here.
programName = 'I0001'

log_filename = 'APIScan-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\python\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')

#網站入口
@user_require
def main(request):
    if request.method == 'GET':
        return render(request,'I0001/main.html')

def producsel(request):
    smb = KR_SMbarcode01.SMbarcode()
    smb.beh_no = request.POST.get('en')
    dict_q = smb.producsel()
    return JsonResponse(dict_q,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')

def producdel(request):
    if(request.POST.get('data') != '[]'):
        datalist = json.loads(request.POST.get('data'))
        smb = KR_SMbarcode01.SMbarcode()

        # 產生作業人員記錄
        log = KR_TaskLog.TaskLog()
        log.TL01 = programName
        log.TL04 = request.user
        log.creatLog()

        smb.beh_no = request.POST.get('en')
        smb.IM_SANO1 = '刪除'
        smb.SMB01 = log.TL02
        smb.SMB03 = 'Y'
        lyear = str(datetime.datetime.now().year)
        sqllist=list()    
        sql_template = f""" UPDATE Top (1) WTQuery.dbo.WeighRecord{lyear} SET Status = '1',InWHno='刪除',updateTime = GETDATE()
            where BARCODE  = ?  """
        for row in datalist:
            smb.id = row['id']
            smb.producdel()
            smb.BARCODE = row['BARCODE']
            #smb.producdelWT()
            #smb.BarCodedel()
            ldata = (row['BARCODE'])
            sqllist.append(ldata)
        logging.info('-------upd_barcode----------')    
        if sqllist:
            params = [(item,) for item in sqllist]
            logging.info(params)
            model.upd_barcode(sql_template,params)    
            
    time.sleep(1)
    return JsonResponse('',safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')