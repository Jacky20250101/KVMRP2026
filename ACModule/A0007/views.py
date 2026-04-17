from django.shortcuts import render,HttpResponse
from django.http import JsonResponse
import json,threading
import logging
import time, datetime
from main.views import user_require
from model import WS_Product,WS_WorkSheetProduct
from A0007 import model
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
        logging.info(grouped_data)
        menustr=""
        menustr = Common.getmenu(grouped_data)

        return render(request,'A0007.html',{"menustr": menustr})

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
        comp = request.session['comp']
        logging.info('-----------------ACNO--------------')
        #acnum = request.POST.get('acno','')
        stype = request.POST.get('stype','')
        acnolist = list()
        if (stype=="1"):
            acnolist = model.PJlist(comp)
        else:
            acnolist = model.ACNO(comp)
        
        return JsonResponse(acnolist,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
        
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
    logging.info('-----------------ACNO--------------')
    if request.method == 'POST':
        comp = request.session['comp']
        cpplist = model.ACPPList(comp)
        logging.info(cpplist)
        return JsonResponse(cpplist,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
    else:
        return JsonResponse('',safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
        
def PickMin(request):
    logging.info('---------CPNOList ---------------')
    if request.method == 'POST':
        comp = request.session['comp']
        cpnum = request.POST.get('cpnum',None)
        if cpnum==None or cpnum=='':
            return JsonResponse('',safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
        
        tbidlist = model.PickMin(comp,cpnum)
        
        logging.info(tbidlist[0])
        return JsonResponse(tbidlist[0],safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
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

def Delitem(request):
    # Handle only POST requests
    if request.method == 'POST':
        userno = request.user.username
        comp = request.session['comp']
        cpno = request.POST.get('cpno','')
        if not cpno:
            return JsonResponse({"message": "缺少CPNO參數", "status": "error"}, status=400)
        
        sqllist =[]
        
        mode = request.POST.get('mode','')
        sql = f"""delete from  aaccpp where volno='{comp}' and cpno ='{cpno}'  """
        sqllist.append(sql)
        sql = f"""delete from  aaccpi where volno='{comp}' and cpno ='{cpno}' """
        sqllist.append(sql)
        if sqllist:
            model.execSQLlist(sqllist)
        return JsonResponse({"message": "資料已刪除", "status": "success"})
        # mode = request.POST.get('mode','') # This variable is unused
        
        if not cpno:
            return JsonResponse({"message": "缺少cpno參數", "status": "error"}, status=400)

        try:
            # Use parameterized queries to prevent SQL injection
            sql_del_pp = """DELETE FROM aaccpp WHERE volno=? AND cpno=? AND compid=?"""
            sqllist.append((sql_del_pp, (comp, CPNO, comp)))
            
            sql_del_pi = """DELETE FROM aaccpi WHERE volno=? AND cpno=? AND compid=?"""
            sqllist.append((sql_del_pi, (comp, CPNO, comp)))
            
            model.execSQLlist(sqllist) # Execute the list of parameterized SQL statements
            return JsonResponse({"message": "資料已刪除", "status": "success"})
        except Exception as e:
            logging.error(f"Error deleting item with CPNO: {CPNO}. Error: {e}", exc_info=True)
            return JsonResponse({"message": f"刪除失敗: {str(e)}", "status": "error"}, status=500)
    
    # Return error for unsupported HTTP methods
    return JsonResponse({"message": "不支援的請求方法", "status": "error"}, status=405)

def Saveit(request):
    if request.method == 'POST':
        userno = request.user.username
        comp = request.session['comp']
        sqllist =[]
        obj = json.loads(request.POST['data'])
        mode = request.POST.get('mode','')
        outchkno = request.POST.get('outchkno','')
        if not outchkno:
            return JsonResponse({"message": "缺少outchkno參數", "status": "error"}, status=400)
        duedt = request.POST.get('duedt','')
        indt = request.POST.get('indt', '')
        recdt = request.POST.get('recdt', '')
        sumprice = request.POST.get('sumprice', '0')
        vendno = request.POST.get('vendno', '')
        bankacno = request.POST.get('bankacno', '')
        chktype = request.POST.get('chktype', '')
        remark = request.POST.get('remark','')
        daysnum = request.POST.get('daysnum','0')
        chkval = request.POST.get('chkval','0')
        if mode=="0":
            sql = f"""insert aacoutche(compid,outchkno,indt,duedt,recdt,sumprice,duedays,vendno,bankacno,remark ,chktype)
             values('{comp}','{cpno}','{cpdate}','{duedt}','{recdt}',{pdebit},{duedays},'{vendno}','{bankacno}','{remark}','{chktype}') """
            sqllist.append(sql)
            sql = f"""update aacBrBsChkop set hasused=1 where compid='{comp}' and refno='{cpno}' """
            
            sqllist.append(sql)

        elif mode=="1":
            sql = f"""update aacoutche set indt='{cpdate}',duedt='{duedt}',recdt='{recdt}',sumprice={pdebit},duedays={duedays},vendno='{vendno}',bankacno='{bankacno}',remark='{remark}',chktype='{chktype}' where compid='{comp}' and outchkno ='{cpno}' """
            sqllist.append(sql)
        elif mode=="D":
            sql = f"""delete from  aacoutche where compid='{comp}' and outchkno ='{cpno}'  """
            sqllist.append(sql)
            sql = f"""delete from  aaccpi where compid='{comp}' and cpno ='{cpno}' """
            sqllist.append(sql)
        logging.info(obj)
        if mode !="D":
            for row in obj:
                sql=""
                dflg = row['MSTATUS']
                acno = row['acno']
                sortno = row['sortno']
                if acno :
                    projectno = row['projectno']
                    remark = row['Remark']
                    dctype = row['dctype']
                    pdebit = row['pdebit']
                    pcredit = row['pcredit']
                    seqno = row['seqno']
                    if (dflg=="N" ): 
                        sql = f"""insert aaccpi(cpno,acno ,createby,compid,pdebit,pcredit,remark,persno,sortno,dctype) 
                    values('{cpno}','{acno}','{userno}','{comp}',{pdebit},{pcredit},'{remark}','{projectno}',{sortno},'{dctype}') """
                    elif (dflg=="U" and acno !=""):
                        sql = f"""update aaccpi set sortno={sortno},dctype='{dctype}',persno='{projectno}',acno='{acno}',remark='{remark}',pdebit={pdebit},pcredit={pcredit},lasteditdt=getdate(),lasteditby='{userno}'
                    where  cpno= '{cpno}' and seqno ='{seqno}' """
                    elif (dflg=="D" ):
                        sql = f"""delete from aaccpi where cpno= '{cpno}' and seqno ='{seqno}' """
                    if sql:
                        sqllist.append(sql)
    
        if sqllist:
            model.execSQLlist(sqllist)
    return JsonResponse({"message": "資料已成功儲存", "status": "success"})
    
def workOrder_s(request):
    if request.POST.get('PN') == None:
        return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    wsWP = WS_WorkSheetProduct.WorkSheetProduct()
    wsWP.PN = request.POST.get('PN')
    wsWP.PackageCode = request.POST.get('PackageCode')
    dict_q = wsWP.get_PN()
    return JsonResponse(dict_q, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')