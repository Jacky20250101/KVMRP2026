#import logging
from django.shortcuts import render,redirect,HttpResponse
from django.contrib import messages
from django.urls.base import reverse
from django.contrib.sessions.models import Session
from datetime import datetime,timedelta
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from model.Common import Common
from model import KR_SMfactor,BPMSysUsers
from main import model
import json, time, datetime
from itertools import groupby
from operator import itemgetter

import logging

programName = 'S0001'
log_filename = 'S0001-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\Test\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')
                        
# Create your views here.
def main(request):
    logging.info('-------------main grouped_data-------------')
    if request.method == 'GET':
        if not request.user.is_authenticated:
            return redirect('/account/login')
        
        userrgt = request.session.get('user_permissions', [])
        logging.info(userrgt)

        # **使用 groupby() 進行分組**
        grouped_data = {
            key: list(items)
            for key, items in groupby(userrgt, key=itemgetter('moduno', 'modudesc'))
        }
        logging.info('---------------grouped_data---------------')
        logging.info(grouped_data)
        menustr=""
        menustr = Common.getmenu(grouped_data)
        
        """
        for (moduno, modudesc), funcs in grouped_data.items():
            menustr = ''
            <li class='nav-item active dropdown'>
                <a class='nav-link dropdown-toggle' href='#' id='{moduno}Management' role='button' data-toggle='dropdown' aria-haspopup='true' aria-expanded='false'>
                   {modudesc}
                </a>
                <div class='dropdown-menu' aria-labelledby='{moduno}Management'>
                
                    {getfunclist(funcs,moduno)}
                
                </div>
            </li>
            """
        logging.info(menustr)
        return render(request,'main/main.html',{"menustr": menustr})
def getfunclist(fdata,moduno):
    funcstr=""
    for item in fdata:
        funcstr += f"""<a class='dropdown-item' href='/{moduno}/{item['funcno']}/'>{item['funcno']}-{item['funcdesc']}</a> """
    return funcstr
    
@csrf_exempt
def formno(request):
    logging.info('-------------formno-------------')
    #data = json.loads(request.body.decode('utf-8'))  # 解析 JSON
    #cpno = data.get('formno')
    cpno = request.POST.get('formno', '')
    if cpno=='':
        data = json.loads(request.body.decode('utf-8'))  # 解析 JSON
        cpno = data.get('formno')
    formlist = list()
    #cpno = request.POST.get('formno', None)
    logging.info(cpno)
    if cpno == None:
        return JsonResponse(formlist,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
    formlist =  model.getformnum(cpno)
    logging.info(formlist)
    return JsonResponse(formlist[0],safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')

@csrf_exempt
def compformno(request):
    logging.info('-------------formno-------------')
    #data = json.loads(request.body.decode('utf-8'))  # 解析 JSON
    #cpno = data.get('formno')
    comp = request.POST.get('comp', '')
    cpno = request.POST.get('formno', '')
    if cpno=='':
        data = json.loads(request.body.decode('utf-8'))  # 解析 JSON
        cpno = data.get('formno')
    formlist = list()
    #cpno = request.POST.get('formno', None)
    logging.info(cpno)
    if cpno == None:
        return JsonResponse(formlist,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
    formlist =  model.compformno(cpno,comp)
    logging.info(formlist)
    return JsonResponse(formlist[0],safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
    
@csrf_exempt
def getunit(request):
    unitlist =  model.getunit()
    return JsonResponse(unitlist,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')

@csrf_exempt
def partinfo(request):
    unitlist =  model.partinfo()
    return JsonResponse(unitlist,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
    
def comp(request):
    if request.method == 'GET':
        return render(request,'main/main.html')
    if request.POST['case'] == '1':
        result= model.getcomp()
        logging.info(result)
        return JsonResponse(result,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
        
def user_require(func):
    def auth(request,*args,**kwargs):
        if not request.user.is_active:
            messages.error(request,'請登入帳號')
            return redirect(reverse('account:login')+'?next='+request.get_full_path())
        return func(request,*args,**kwargs)
    return auth

#Session查詢
def getSession(request):
    sid = request.COOKIES['sessionid']
    s = Session.objects.get(pk=sid)
    s = [{'endtime':(s.expire_date+timedelta(hours=8)).strftime('%Y-%m-%d %H:%M:%S')}]
    return JsonResponse(s,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')

def Product_H(request):
    return JsonResponse(model.get_Product_H(),safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')

@csrf_exempt
def testPOST(request):
    test = [{"_id":"10","name":"abc","grade":"40"}]
    return JsonResponse(test, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')