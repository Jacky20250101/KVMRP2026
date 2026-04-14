from django.shortcuts import render,redirect,HttpResponse
from django.http import JsonResponse
import json,threading

from main.views import user_require
from model import KR_SMbarcode01
from model import KR_TaskLog

# Create your views here.
programName = 'KV0004'

#網站入口
@user_require
def main(request):
    if request.method == 'GET':
        return render(request,'KV0004/main.html',locals())

#庫存統計
def warehose(request):
    smb = KR_SMbarcode01.SMbarcode()
    smb.beh_no = request.POST.get('en')
    dict_q=smb.warehose()
    return JsonResponse(dict_q,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')

#統計明細
def warehose_s(request):
    if request.POST.get('PR_NO') == None:
        return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    smb = KR_SMbarcode01.SMbarcode()
    en = request.POST.get('en')
    beh = """'{en}'"""
    if en =="N" or en=="I":
       beh = """ 'N','I' """
            
    
    smb.beh_no = beh
    smb.SM_DATE = request.POST.get('SM_DATE')
    smb.PR_NO = request.POST.get('PR_NO')
    smb.PR_SIZE = request.POST.get('PR_SIZE')
    dict_q = smb.warehose_s()

    return JsonResponse(dict_q, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

#整批庫存挑整
def warehoseRevision(request):
    if(request.POST.get('data') != '[]'):
        datalist = json.loads(request.POST.get('data'))
        smb = KR_SMbarcode01.SMbarcode()

        # 產生作業人員記錄
        log = KR_TaskLog.TaskLog()
        log.TL01 = programName
        log.TL04 = request.user
        log.creatLog()

        #庫存調整
        for row in datalist:
            smb.beh_no = row['beh_no']
            smb.IM_SANO1 = log.TL02
            smb.SM_DATE = row['SM_DATE']
            smb.PR_NO = row['PR_NO']
            smb.PR_SIZE = row['PR_SIZE']
            smb.SMB01 = log.TL02
            smb.warehoseRevision()
    return HttpResponse('1')

#單筆選取庫存調整
def warehoseRevision_s(request):
    if(request.POST.get('data') != '[]'):
        datalist = json.loads(request.POST.get('data'))
        smb = KR_SMbarcode01.SMbarcode()

        #產生作業人員記錄
        log = KR_TaskLog.TaskLog()
        log.TL01 = programName
        log.TL04 = request.user
        log.creatLog()

        #庫存調整
        for row in datalist:
            smb.beh_no = row['beh_no']
            smb.IM_SANO1 = log.TL02
            smb.id = row['id']
            smb.SMB01 = log.TL02
            smb.warehoseRevision_s()
    return HttpResponse('1')