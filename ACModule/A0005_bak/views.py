from django.shortcuts import render,HttpResponse
from django.http import JsonResponse
import json,threading
import logging, datetime
from main.views import user_require
from A0005 import model
from model.Common import Common
from itertools import groupby
from operator import itemgetter


# Create your views here.
programName = 'API'
log_filename = 'APIScan-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\python\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')
                        
#網站入口
@user_require
def main(request):
    if request.method == 'GET':
        comp = request.session.get('comp')
        logging.info('-------A00005-----------')
        logging.info(comp)
        userrgt = request.session.get('user_permissions', [])
        #userrgt.sort(key=itemgetter('moduno', 'modudesc'))

        # **使用 groupby() 進行分組**
        grouped_data = {
            key: list(items)
            for key, items in groupby(userrgt, key=itemgetter('moduno', 'modudesc'))
        }
        menustr=""
        menustr = Common.getmenu(grouped_data)
        return render(request,'A0005.html',{"menustr": menustr})

def ACCNOList(request):
    ls = model.ACCNOList()
        
    return JsonResponse(ls, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
   
   
    
def ACCNOEdit(request):
    logging.info('----------ACCNOEdit------')
    pno = request.POST.get('pno',None)
    logging.info(pno)
    ls = model.getPJ(pno)
    if ls:
        resp= ls[0]
    else :
        resp ={'projectno':'' ,'projectname':''}
    return JsonResponse(resp, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

def aacrptzch(request):
    
    projectno = request.POST.get('projectno',None)
    projectname = request.POST.get('projectname',None)
    projecttext = request.POST.get('projecttext',None)
    remark = request.POST.get('remark',None)
    sql = f"""insert into aacproject(projectno,projectname,projecttext,remark) 
            values('{projectno}','{projectname}','{projecttext}','{remark}') """
    
    model.up_PJ(sql)
    return JsonResponse({"message": "資料已成功儲存", "status": "success"})
    