from django.shortcuts import render,HttpResponse
from django.http import JsonResponse
import json,threading
import logging
import time, datetime
from main.views import user_require
from model import WS_Product,WS_WorkSheetProduct
from BA003 import model
from model.Common import Common
from itertools import groupby
from operator import itemgetter

log_filename = 'APIScan-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\Test\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')
                        
#網站入口
@user_require
def main(request):
    logging.info('-----main-------' +str(request.method))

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
        return render(request,'BA003.html',{"menustr": menustr})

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
        
def TBIDList(request):
    if request.method == 'POST':
        tbidlist = model.TBIDList()
        logging.info(tbidlist)
        return JsonResponse(tbidlist,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
    else:
        return JsonResponse('',safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
        
def aacrptzci(request):
    if request.method == 'POST':
        tbid = request.POST.get('tbid',None)
        seqno = request.POST.get('seqno',None)
        obj = json.loads(request.POST['data'])
        logging.info('-------pickMin----------')
        logging.info(tbid)
        logging.info(obj)
        Addlist = []
        Updlist = []
        Updsql = """update dbo.aacrptzci set sortno=?,acno=?,acrela=?,isacno=?  where [tbid]=? and [oseqno]=? """
        
       
        Inssql = """Insert dbo.aacrptzci(thisseqno,oseqno,sortno,acno,tbid,acrela,isacno) 
            values(newid(),?,?,?,?,?,?) """
            
        for row in obj:
            if row['STATUS']== "N":
                ldata = ('{'+str(seqno)+'}',row['SORTNO'],row['ACNO'],tbid,row['ACRELA'],row['ISACNO'])
                Addlist.append(ldata)
            elif row['STATUS'] =="U":
                ldata = (row['SORTNO'],tbid,row['ACNO'],row['ACRELA'],row['ISACNO'],tbid,'{'+str(seqno)+'}')
                Updlist.append(ldata)
        if len(Inssql)>0:
            logging.info(Addlist)
            #model.up_SQL(Inssql,Addlist)
            
        if len(Updsql)>0:
            logging.info(Updlist)
            #model.up_SQL(Updsql,Updlist)
                
    return JsonResponse('',safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
    
def ACPPList(request):
    if request.method == 'POST':
        cpplist = model.ACPPList()
        logging.info(cpplist)
        return JsonResponse(cpplist,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
    else:
        return JsonResponse('',safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
 
def PickMin(request):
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
        
def PickDetail(request):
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
        
def PickMin01(request):
    logging.info('---------PickMin ---------------')
    if request.method == 'POST':
        cpnum = request.POST.get('cpnum',None)
        if cpnum==None or cpnum=='':
            return JsonResponse('',safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
        
        tbidlist = model.PickMin(cpnum)
        #logging.info(tbidlist)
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