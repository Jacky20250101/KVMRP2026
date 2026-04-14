from django.shortcuts import render,HttpResponse
from django.http import JsonResponse
import json,threading
import logging, datetime
from main.views import user_require
from BA004 import model
from model.Common import Common
from itertools import groupby
from operator import itemgetter


# Create your views here.
programName = 'API'
log_filename = 'APIScan-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\Test\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')
                        
#網站入口
@user_require
def main(request):
    if request.method == 'GET':
        comp = request.session.get('comp', '')
        logging.info('-----------comp--------------')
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
        return render(request,'BA004.html',{"menustr": menustr,"comp":comp})

def PROD(request):
    logging.info('---------PROD----------')
    comp = request.session.get('comp', '')
    ls = model.PROD(comp)
    logging.info(ls)
    return JsonResponse(ls, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

def PRODDOCU(request):
    logging.info('---------PRODDOCU----------')
    partno = request.POST.get('partno', None)
    comp = request.session.get('comp', '')
    ls = model.PRODDOCU(comp,partno)
    logging.info(ls)
    return JsonResponse(ls[0], safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

def parttype(request):
    logging.info('---------PRODDOCU----------')
    seltype = request.POST.get('seltype', None)

    ls = model.parttype(seltype)

    logging.info(ls)
    return JsonResponse(ls, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

def Saveit(request):
    logging.info('----BA003 Saveit--------')
    resp={"resp":"Data saving failed!"}
    body_unicode = request.body.decode('utf-8')
    body_data = json.loads(body_unicode)
    partno = body_data.get("partno")
    mode = body_data.get("mode")
    pkkey = body_data.get("pkkey")
    datas = body_data.get("datas")
    if datas:
        inscolumns = list(datas.keys())
        #inscolumns = columns.split(',')
        tablename = body_data.get("tablename")
        #datas = body_data.get("datas",{})
        pkkeys = [k for k in pkkey.split(',') ]
        updcolumns = [col for col in inscolumns if col not in pkkeys]
        
        updsql=""
        logging.info(datas)
        if mode=="1":
            updsql = f"update {tablename} set {Common.SetSQLstring(updcolumns,datas,", ")} where {Common.SetSQLwhere(pkkeys,datas," and ")}"
            
        elif mode=="0":
            columns_str = ", ".join(inscolumns)
            values_str = ", ".join([f"'{datas[col]}'" if isinstance(datas[col], str) else str(datas[col]) for col in inscolumns])
            updsql = f"insert into {tablename} ({columns_str}) values({values_str})"
        logging.info(updsql)
        if updsql:
            #model.insupdSQL(updsql)
            resp={"resp":updsql}
        

    return JsonResponse(resp,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
    
