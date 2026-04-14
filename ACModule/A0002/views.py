from django.shortcuts import render,HttpResponse
from django.http import JsonResponse
import json,threading
import logging
import time, datetime
from main.views import user_require
from model import WS_Product,WS_WorkSheetProduct
from A0002 import model
from model.Common import Common
from itertools import groupby
from operator import itemgetter
# Create your views here.

log_filename = 'APIScan-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\Test\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')
                        
#網站入口
@user_require
def main(request):
    logging.info('-----A0002main-------' +str(request.method))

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
        return render(request,'A0002.html',{"menustr": menustr})

def aacrptzch(request):
    if request.method == 'POST':
        tbid = request.POST.get('tbid',None)
        obj = json.loads(request.POST['data'])
        logging.info('-------pickMin----------')
        logging.info(tbid)
        logging.info(obj)
        Addlist = []
        Updlist = []
        Updsql = "update dbo.aacrptzch set itemname=?  where [tbid]=? and [seqno]=? "
    
        
        Inssql = """Insert dbo.aacrptzch(seqno,tbid,orderseq,itemname) 
            values(newid(),?,?,?) """
            
        for row in obj:
            if row['MSTATUS'] =="N":
                ldata = (row['ITEMNAME'],tbid,row['SEQNO'])
                Addlist.append(ldata)
            elif row['MSTATUS']== "U":
                ldata = (tbid,row['ORDERSEQ'],row['ITEMNAME'])
                Updlist.append(ldata)
        if len(Inssql)>0:
            model.up_SQL(Inssql,Addlist)
            
        if len(Updsql)>0:
            model.up_SQL(Updsql,Updlist)
                
    return JsonResponse('',safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
    
def ACNO(request):
    if request.method == 'POST':
        logging.info('-----------------ACNO--------------')
        acnum = request.POST.get('acno',None)
        logging.info(acnum)
        acnolist = model.ACNO(acnum)
        logging.info(acnolist)
        return JsonResponse(acnolist,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
        
def SaveDetail(request):
    if request.method == 'POST':
        tbid = request.POST.get('tbid',None)
        seqno = request.POST.get('seqno',None)
        obj = json.loads(request.POST['data'])
        logging.info('-------SaveDetail----------')
        logging.info(tbid)
        logging.info(obj)
        sqllist = []
        Updlist = []
        Updsql = """update dbo.aacprofiti set sortno=,acno=?  where [tbid]=? and [oseqno]=? """
        sqlstr=""
       
        Inssql = """Insert dbo.aacprofiti(seqno,oseqno,sortno,acno,tbid,acrela,isacno) 
            values(newid(),?,?,?,?,?,?) """
            
        for row in obj:
            if row['STATUS']== "N":
                sqlstr = f"""Insert dbo.aacprofiti(seqno,oseqno,sortno,acno,tbid,acrela,isacno) 
                values('{seqno}',newid(),{row['SORTNO']},{row['SORTNO']},'{row['ACNO']}','{tbid}','1',1) """
                sqllist.append(sqlstr)
            elif row['STATUS'] =="U":
                sqlstr = f"""update dbo.aacprofiti set sortno={row['SORTNO']},acno='{row['ACNO']}'  where [tbid]=? and [oseqno]=? """
                sqllist.append(sqlstr)
            elif row['STATUS'] == "D":
                sqlstr = f"""delete from  dbo.aacprofiti  where [tbid]='{tbid}' and [oseqno]='{row['OSEQNO']}'  """
                sqllist.append(sqlstr)

        if len(sqllist)>0:
            logging.info(sqllist)
            #model.up_SQL(sqllist)
                
    return JsonResponse('',safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
    
def TBIDList(request):
    logging.info('-------TBIDList----------')
    if request.method == 'POST':
        tbidlist = model.TBIDList()
        logging.info(tbidlist)
        return JsonResponse(tbidlist,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
    else:
        return JsonResponse('',safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')

def PickMin(request):
    logging.info('---------PickMin ---------------')
    if request.method == 'POST':
        tbid = request.POST.get('tbid',None)
        if tbid==None or tbid=='':
            return JsonResponse('',safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
        
        tbidlist = model.PickMin(tbid)
        #logging.info(tbidlist)
        return JsonResponse(tbidlist,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
    else:
        return JsonResponse('',safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
        
def PickDetail(request):
    logging.info('---------PickDetail ---------------')
    if request.method == 'POST':
        tbid = request.POST.get('tbid',None)
        seqno = request.POST.get('seqno',None)
        logging.info('---------tbid ---------------')
        logging.info('---------seqno ---------------')
        if tbid==None or tbid=='':
            return JsonResponse('',safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
            
        seqnum = '{' + str(seqno) +'}'
        sql = f"""
            select a.SORTNO,a.ACNO,ACNAME,OSEQNO from aacrptzci aacrptzch a
            left join aacno b on a.acno=b.acno
            where  tbid='{tbid}'
            and oseqno='{seqnum}'
            order by a.sortno
        """
        logging.info(sql)
        tbidlist = model.PickDetail(tbid,seqno)
        logging.info(tbidlist)
        return JsonResponse(tbidlist,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
    else:
        return JsonResponse('',safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
        
def PickMin01(request):
    logging.info('---------PickMin---------------')
    if request.method == 'POST':
        #tbid = request.POST.get('tbid')
        #tbid = request.POST['tbid']
        tbid = request.POST.get('tbid',None)
        if tbid==None or tbid=='':
            return JsonResponse('',safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
        
        tbidlist = model.PickMin(tbid)
        logging.info(tbidlist)
        return JsonResponse(tbidlist,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
    else:
        return JsonResponse('',safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
        
def PickDetail01(request):
    if request.method == 'POST':
        tbid = request.POST.get('tbid',None)
        seqno = request.POST.get('seqno',None)       
        
        if tbid==None or tbid=='':
            return JsonResponse('',safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
            
        seqnum = '{' + str(seqno) +'}'
        sql = f"""
            select a.SORTNO,a.ACNO,ACNAME,OSEQNO from aacrptzci aacrptzch a
            left join aacno b on a.acno=b.acno
            where  tbid='{tbid}'
            and oseqno='{seqnum}'
            order by a.sortno
        """
        logging.info(sql)
        tbidlist = model.PickDetail(tbid,seqno)
        logging.info(tbidlist)
        return JsonResponse(tbidlist,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
    else:
        return JsonResponse('',safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
        
def barcodedata(request):
    #wsP = WS_Product.Product()
    dict_q = list()
    return JsonResponse(dict_q,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
    
def workOrder_s(request):
    if request.POST.get('PN') == None:
        return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    wsWP = WS_WorkSheetProduct.WorkSheetProduct()
    wsWP.PN = request.POST.get('PN')
    wsWP.PackageCode = request.POST.get('PackageCode')
    dict_q = wsWP.get_PN()
    return JsonResponse(dict_q, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')