from django.shortcuts import render,HttpResponse
from django.http import JsonResponse
import json,threading,time
import datetime
from main.views import user_require
from model import KR_SMbarcode01
from model import KR_TaskLog

# Create your views here.
programName = 'I0002'

#網站入口
@user_require
def main(request):
    if request.method == 'GET':
        return render(request,'I0002/main.html')

#被刪除的標籤明細
def barcodeDelData(request):
    smb = KR_SMbarcode01.SMbarcode()
    
    
    smb.beh_no = request.POST.get('en')
    smb.IM_SAdate = request.POST.get('date')
    dict_q = smb.barcodeDelData()
    return JsonResponse(dict_q,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')

#還原被刪除的標籤
def barcodeReDel(request):
    if (request.POST.get('data') != '[]'):
        datalist = json.loads(request.POST.get('data'))
        smb = KR_SMbarcode01.SMbarcode()

        # 產生作業人員記錄
        log = KR_TaskLog.TaskLog()
        log.TL01 = programName
        log.TL04 = request.user
        log.creatLog()
        smb.SMB02= str(datetime.datetime.now().year)
        for row in datalist:
            smb.id = row['id']
            smb.SMB03 = 'N'
            smb.SMB04 = log.TL02
            smb.BARCODE= row['BARCODE']
            smb.barcodeReDel()
            smb.WTbarcodeReDel()
    time.sleep(1)
    return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')