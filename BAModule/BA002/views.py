from django.shortcuts import render,HttpResponse
from django.http import JsonResponse
import json,threading
import logging, datetime
from main.views import user_require
from BA002 import model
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
        return render(request,'BA002.html',{"menustr": menustr,"comp":comp})

def PROD(request):
    logging.info('---------PROD----------')
    comp = request.session.get('comp', '')
    ls = model.PROD(comp)
    logging.info(ls)
    return JsonResponse(ls, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

def PRODDOCU(request):
    logging.info('---------PRODDOCU----------')
    partno = request.POST.get('partno', None)
    ls = model.PRODDOCU(partno)
    logging.info(ls)
    return JsonResponse(ls[0], safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

def parttype(request):
    logging.info('---------PRODDOCU----------')
    seltype = request.POST.get('seltype', None)

    ls = model.parttype(seltype)

    logging.info(ls)
    return JsonResponse(ls, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

def taxtype(request):
    logging.info('---------PRODDOCU----------')

    ls = model.taxtype()

    logging.info(ls)
    return JsonResponse(ls, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    
def Saveit(request):
    logging.info('----Saveit--------')
    esp={"resp":"Data saving failed!"}
    body_unicode = request.body.decode('utf-8')
    body_data = json.loads(body_unicode)

    partno = body_data.get("partno")
    mode = body_data.get("mode")
    columns = body_data.get("columns")
    columns_list = columns.split(',')
    tablename = body_data.get("tablename")
    datas = body_data.get("datas",{})
    logging.info(datas)
    inscolumns = [k for k in datas.keys() ]
    
    updcolumns = [k for k in datas.keys() if k not in columns_list]
    updsql=""
    logging.info(inscolumns)
    if mode=="1":
        updsql = f"update {tablename} set {Common.SetSQLstring(updcolumns,datas,", ")} where {Common.SetSQLwhere(columns_list,datas)}"
        #model.insupdSQL(updsql)
    elif mode=="0":
        addlist = list()
        columns_str = ", ".join(inscolumns)
        #values_str = ", ".join([f"?" for rname in inscolumns])
        values_str = ", ".join(["?" for _ in inscolumns])
        #values_str1 = ", ".join([f"%({datas[rname]})s" for rname in inscolumns])  
        updsql = f"insert into {tablename} ({columns_str}) values({values_str})"
        
        logging.info(updsql)
        logging.info([datas[rname] for rname in inscolumns])
        model.execMany(updsql, [[datas[rname] for rname in inscolumns]])
    if updsql:
        #model.insupdSQL(updsql)
        resp={"resp":"OK"}

    return JsonResponse(resp,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
    
