from django.shortcuts import render,HttpResponse
from django.http import JsonResponse
import json,threading
import logging, datetime
from main.views import user_require
from A0001 import model
from model.Common import Common
from itertools import groupby
from operator import itemgetter


# Create your views here.
programName = 'A0001'
log_filename = 'APIScan-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\2026\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')
                        
#網站入口
@user_require
def main(request):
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
        return render(request,'A0001.html',{"menustr": menustr})

def ACCNOList(request):
    comp = request.session['comp']
    ls = model.ACCNOList(comp)
        
    return JsonResponse(ls, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

def PLNO(request):
    if request.method == 'POST':
        comp = request.session['comp']
        logging.info('-----------------ACNO--------------')
        #acnum = request.POST.get('acno','')
        acnolist = list()
        acnolist = model.PLNO()
       
        return JsonResponse(acnolist,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
 

def BALNO(request):
    if request.method == 'POST':
        comp = request.session['comp']
        logging.info('-----------------ACNO--------------')
        #acnum = request.POST.get('acno','')
        acnolist = list()
        acnolist = model.BALNO()
       
        return JsonResponse(acnolist,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
 
   
def ACCNOEdit(request):
    ls = model.ACNOList()
    return JsonResponse(ls, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

def actp(request):
    ls= model.get_actp()
    return JsonResponse(ls,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')

def Saveit(request):
    logging.info('--------Saveit-------')
    if request.method == 'POST':
        comp = request.session['comp']
        try:
            data = json.loads(request.body.decode('utf-8'))  # 解析 JSON
            mode = data.get('mode')
            acno = data.get('acno')
            acname = data.get('acname')
            dctype = data.get('dctype')
            plno = data.get('plno')
            actp = data.get('actp')
            balanceno = data.get('balanceno')
            
            
            updsql=""
            if mode=="1" :
                addsql =""
                updsql =f""" update dbo.aacno set  acname='{acname}',dctype='{dctype}',actp='{actp}',plno='{plno}',balanceno='{balanceno}',lasteditdt=getdate()
                    where compid='{comp}' and acno='{acno}'
                """
                model.updcmd(updsql)
                return JsonResponse({"message": "資料已更新", "status": "success"})
            elif mode=="0":
                chkpwd = Common.encode(password)
                updsql =f"""
                    insert into dbo.aacno(acno,acname,dctype,actp,plno,balanceno) 
                    values('{acno}','{acname}','{dctype}','{actp}','{plno}','{balanceno}')
                """
                model.updcmd(updsql)
                return JsonResponse({"message": "資料已新增", "status": "success"})
        except json.JSONDecodeError:
            return JsonResponse({"error": "無效的 JSON 數據"}, status=400)

    return JsonResponse({"error": "只接受 POST 請求"}, status=405)