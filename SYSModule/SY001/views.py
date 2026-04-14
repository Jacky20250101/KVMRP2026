from django.shortcuts import render,HttpResponse
from django.http import JsonResponse
import json,threading
import logging
from main.views import user_require
from SY001 import model
from model.Common import Common
from datetime import datetime, timedelta
from itertools import groupby
from operator import itemgetter

# Create your views here.
programName = 'API'
log_filename = 'APIScan-'+ datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\Test\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')
                        
#網站入口
@user_require
def main(request):
    if request.method == 'GET':
        userrgt = request.session.get('user_permissions', [])
        logging.info(userrgt)
        today = datetime.today()
        three_days_ago = today - timedelta(days=3)

        grouped_data = {
            key: list(items)
            for key, items in groupby(userrgt, key=itemgetter('moduno', 'modudesc'))
        }
        menustr = Common.getmenu(grouped_data)
        return render(request, 'SY001.html', {"menustr": menustr})

def UserList(request):
    comp = request.session['comp']
    ls = model.UserList(comp)
        
    return JsonResponse(ls, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
   
def Useredit(request):
    userno = request.POST.get('userno')
    ls = model.Useredit(userno)
    return JsonResponse(ls, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
  

def Saveit(request):
    logging.info('--------Saveit-------')
    if request.method == 'POST':
        try:
            data = json.loads(request.body.decode('utf-8'))  # 解析 JSON
            mode = data.get('mode')
            userno = data.get('userno')
            lname = data.get('lname')
            employeeno = data.get('employeeno')
            susedate = data.get('susedate')
            eusedate = data.get('eusedate')
            disabled = data.get('disabled')
            deptno = data.get('deptno')
            offtel = data.get('offtel')
            movetel = data.get('movetel')
            Email = data.get('Email')
            password = data.get('pwd')
            
            updsql=""
            if mode=="1" :
                addsql =""
                if(password!=""):
                    chkpwd = Common.encode(password)
                    addsql = f""" ,password='{chkpwd}' """
                updsql =f""" update dbo.asyuser set  lname='{lname}',employeeno='{employeeno}',disabled={disabled},susedate='{susedate}',eusedate='{eusedate}',offtel='{offtel}',movetel='{movetel}',deptno='{deptno}',Email='{Email}' {addsql}
                    where userno='{userno}'
                """
            elif mode=="0":
                chkpwd = Common.encode(password)
                updsql =f"""
                    insert into dbo.asyuser(userno,lname,employeeno,susedate,eusedate,disabled,deptno,Email,password) 
                    values('{userno}','{lname}','{employeeno}','{susedate}','{eusedate}',{disabled},'{deptno}','{Email}','{password}')
                """
            logging.info(updsql)
            model.updcmd(updsql)
            return JsonResponse({"message": "資料已成功儲存", "status": "success"})
        except json.JSONDecodeError:
            return JsonResponse({"error": "無效的 JSON 數據"}, status=400)

    return JsonResponse({"error": "只接受 POST 請求"}, status=405)
