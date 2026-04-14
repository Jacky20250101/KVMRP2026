from django.shortcuts import render,HttpResponse
from django.http import JsonResponse
import json,threading

from main.views import user_require
from model import BPMSysUsers,WS_Account,WS_WorkSheet,WS_WorkSheetProduct

# Create your views here.
programName = 'P0002'

#網站入口
@user_require
def main(request):
    if request.method == 'GET':
        return render(request,'P0002/main.html')

    if request.POST['case'] == '1':
        bpm = BPMSysUsers.BPMSysUsers()
        bpm.Account = request.user
        operation = bpm.getOperation()
        en = str()
        for row in operation:
            en += ',' if en else ""
            en += "'"+row+"'"
        wsA = WS_Account.Account()
        wsA.Code = en
        dict_q = wsA.get()
        return JsonResponse(dict_q,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
def workOrder(request):
    wsW = WS_WorkSheet.WorkSheet()
    wsW.AID = request.POST.get('ID')
    dict_q = wsW.get()
    return JsonResponse(dict_q,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')

def workOrder_s(request):
    if request.POST.get('WSName') == 'None':
        return JsonResponse('',safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
    wsWP = WS_WorkSheetProduct.WorkSheetProduct()
    wsWP.WSName = request.POST.get('WSName')
    dict_q = wsWP.get()
    return JsonResponse(dict_q, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
