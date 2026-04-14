from django.shortcuts import render,HttpResponse
from django.http import JsonResponse
import json

from DBConnect import DBComector
from main.views import user_require

# Create your views here.
@user_require
def main(request):
    return render(request, 'KV0001/main.html')
def Q_SMfactor(request):
    pams = request.GET
    add = list()
    sql = "select * from SMfactor where status = 'Y'"
    dict_q = DBComector.executeQuery('KV',sql,add)
    return JsonResponse(dict_q,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')

def Q_ITFILE_D_G(request):
    pams = request.POST
    if pams.get('date') != None:
        sql = """select ITFILE_D.ISEQ,case when STATUS = 'N' then '未確認' when STATUS = 'E' then '確認'end STATUS,ITFILE_M.FACTORY_NO,
        DOCNO,CONVERT(varchar(100), CR_DATE, 23) CR_DATE,DOC_TYPE,count(ITFILE_D.BARCODE) amount from ITFILE_D 
        LEFT JOIN ITFILE_M on ITFILE_M.ISEQ = ITFILE_D.ISEQ 
        where 
        CONVERT(varchar(100), CR_DATE, 23) = '"""+pams['date']+"""' 
        AND FACTORY_NO = '"""+pams['en']+"""' 
        AND STATUS LIKE '"""+pams['status']+"""'
        and IS_DEL <> '1' 
        and DOC_TYPE <> '00' 
        GROUP BY ITFILE_D.ISEQ,DOCNO,CONVERT(varchar(100), CR_DATE, 23),DOC_TYPE,ITFILE_M.FACTORY_NO,STATUS 
        ORDER BY ISEQ,DOC_TYPE,DOCNO """
        db_q = DBComector.executeQuery('KV', sql)
    return JsonResponse(db_q, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

def Q_ITFILE_D_S(request):
    pams = request.POST
    if pams.get('ISEQ') != None:
        sql = """select ITFILE_D.ISEQ,SM_DATE,PR_NO,IMA02,count(SMbarcode01.BARCODE) amount,sum(PR_OKW) weight from SMbarcode01 
        LEFT JOIN ITFILE_D on ITFILE_D.BARCODE = SMbarcode01.BARCODE 
        LEFT JOIN ZUSER on ZUSER.USERNO = ITFILE_D.CR_USERNO 
        LEFT JOIN IMA_FILE on ima01 = PR_NO 
        where 
        ITFILE_D.ISEQ = '"""+pams['ISEQ']+"""' 
        and ITFILE_D.DOC_TYPE = '"""+pams['DOC_TYPE']+"""' 
        and ITFILE_D.DOCNO = '"""+pams['DOCNO']+"""' 
        and IS_DEL <> '1' 
        and ZUSER.FACTORY_NO = SMbarcode01.beh_no 
        GROUP BY ITFILE_D.ISEQ,SM_DATE,PR_NO,IMA02 
        ORDER BY PR_NO,SM_DATE """
        db_q = DBComector.executeQuery('KV', sql)
    else:
        db_q = [{'ISEQ':'0'}]
    return JsonResponse(db_q, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

def U_SMbarcode01(request):
    datelist = json.loads(request.POST.get('date'))
    for row in datelist:
        #print(row)
        #更新庫存
        sql = """
            UPDATE SMbarcode01 set SMbarcode01.SMB01 = '1'
            from SMbarcode01 
            LEFT JOIN ITFILE_D on ITFILE_D.BARCODE = SMbarcode01.BARCODE 
            LEFT JOIN ZUSER on ZUSER.USERNO = ITFILE_D.CR_USERNO 
            LEFT JOIN IMA_FILE on ima01 = PR_NO 
            where 
            ITFILE_D.ISEQ = '"""+row['ISEQ']+"""' 
            and ITFILE_D.DOC_TYPE = '"""+row['DOC_TYPE']+"""' 
            and ITFILE_D.DOCNO = '"""+row['DOCNO']+"""' 
            and IS_DEL <> '1' 
            and ZUSER.FACTORY_NO = SMbarcode01.beh_no
            """
        db_s = DBComector.executeSQL('KV', sql)

        if db_s == True:
            #更新刷標狀態
            sql = """
                UPDATE ITFILE_D set STATUS = 'E'
                from ITFILE_D 
                where
                ITFILE_D.ISEQ = '"""+ row['ISEQ'] +"""' 
                and ITFILE_D.DOC_TYPE = '"""+row['DOC_TYPE']+"""' 
                and ITFILE_D.DOCNO = '"""+row['DOCNO']+"""' 
                and IS_DEL <> '1' 
                """
            db_s = DBComector.executeSQL('KV', sql)
    return HttpResponse(1)