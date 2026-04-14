from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

import json,time,threading
import numpy as np
import pandas as pd
import logging, datetime

from API import model
from main import base
from model import KR_PickForm
from model import KR_SMfactor,BPMSysUsers
from model import KR_ITFILE_M
from model import KR_TaskLog
#from model import KR_ITFILE_D
from API.models import KR_ITFILE_D_DAO

# Create your views here.

programName = 'API'
log_filename = 'APIScan-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\Test\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')


@csrf_exempt
def test(request):
    en = request.POST.get('en', None)
    cen = request.POST.get('cen', None)
    cerf = request.POST.get('cerf', None)
    #resp = request.json()
    
    test = [{"_id": "10", "name": "abc", "grade": "40"}]
    logging.info( '-------------------ttt =-------------------' )
    logging.info(en)
    logging.info(cen)
    #logging.info(resp)
    logging.info( '-------------------end =-------------------' )
    
    return JsonResponse(test, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
 
@csrf_exempt
def apiurl(request):
    en = request.POST.get('en', None)
    cen = request.POST.get('cen', None)
    cerf = request.POST.get('cerf', None)
    #resp = request.json()
    
    test = [{"url": "http://192.168.66.172:8010/API/$url", "name": "abc", "grade": "40"}]
    #logging.info(resp)
    logging.info( '-------------------end =-------------------' )
    
    return JsonResponse(test, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    
@csrf_exempt
def getip(request):
    IPAddr = request.META['REMOTE_ADDR']
    test = {"ip": IPAddr}
    return JsonResponse(test, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

@csrf_exempt
def getacno(request):
    plist ={}
    comp = request.session['comp']
    acno = request.POST.get('acno', None)
    nlist = model.getacno(comp,acno)
    if nlist:
        plist = nlist[0]
    
    return JsonResponse(plist, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

@csrf_exempt
def getpjname(request):
    plist ={}
    comp = request.session['comp']
    acno = request.POST.get('acno', None)
    nlist = model.getpjname(comp,acno)
    if nlist:
        plist = nlist[0]
    
    return JsonResponse(plist, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
@csrf_exempt
def Savecommon(request):
    logging.info('----Saveit--------')
    resp={"resp":"Data saving failed!"}
    body_unicode = request.body.decode('utf-8')
    body_data = json.loads(body_unicode)
    logging.info('70')
    partno = body_data.get("partno")
    mode = body_data.get("mode")
    pkkey = body_data.get("pkkey")
    columns = body_data.get("columns")
    inscolumns = columns.split(',')
    datas = body_data.get("datas")
    #{name: body_data.get(name) for name in inscolumns}
    tablename = body_data.get("tablename")
    logging.info('79')
    #datas = body_data.get("datas",{})
    pkkeys = [k for k in pkkey.split(',') ]
    updcolumns = [col for col in inscolumns if col not in pkkeys]
    logging.info('82')
    updsql=""
    logging.info(datas)
    if mode=="1":
        updsql = f"update {tablename} set {SetSQLstring(updcolumns,datas,", ")} where {SetSQLstring(pkkeys,datas," and ")}"
        
    elif mode=="0":
        columns_str = ", ".join(inscolumns)
        values_str = ", ".join([f"'{datas[col]}'" if isinstance(datas[col], str) else str(datas[col]) for col in inscolumns])
        updsql = f"insert into {tablename} ({columns_str}) values({values_str})"
    logging.info(updsql)
    if updsql:
        model.insupdSQL(updsql)
        resp={"resp":"Done!"}

    return JsonResponse(resp,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')

def SetSQLstring(updcolumns, datas , joinstring):
        sqlstr = joinstring.join(
            [
                f"{col} = '{datas[col]}'" if isinstance(datas[col], str)
                else f"{col} = {datas[col]}"
                for col in updcolumns if col in datas
            ]
        )
        return sqlstr
        
@csrf_exempt
def login(requset):
    logging.info( 'login5505:' + requset.POST['user'])
    data = model.ZUSER_Login(requset.POST['user'],requset.POST['pwd'])
    return JsonResponse(data, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

@csrf_exempt
def pickList(request):
    pf, columns = KR_PickForm.PickForm().get2()
    column = [row[0] for row in columns]
    pf_db = pd.DataFrame(np.array(pf), columns=column)

    smf = KR_SMfactor.SMfactor()
    en = request.POST['en']
    smf2, columns = smf.get2()
    column = [row[0] for row in columns]
    smf_db = pd.DataFrame(np.array(smf2), columns=column)

    data, columns = model.pickList(en)


    dataLsit = list()
    for row in data:
        try:
            dataDict = dict()
            dataDict['FUNC'] = "A"
            dataDict['SAOUT_NO'] = row[0][10:]
            dataDict['PR_NO'] = row[1]
            dataDict['SAOUTTmany'] = "%04d" % (row[2]) if row[2] != None else 0
            dataDict['HEIRSHIP'] = row[3] if row[3] != None else "1A"
            dataDict['FORM_NO'] = pf_db[pf_db['PF02'] == row[0][:5]]['PF01'].values[0]
            
            if base.lotship_s8(row[4]) !='B':
                dataDict['LOTSHIP_LOCTION'] = smf_db[smf_db["tt_facno"]==base.lotship_s8(row[4])]["barcode_en"].values
                dataDict['LOTSHIP_LOCTION'] = dataDict['LOTSHIP_LOCTION'][0] if dataDict['LOTSHIP_LOCTION'] else '1Z'
                
            enn = row[4][6:]
            #bct = row[4][-3:]
            #b1=''
            #if(bct=='BCT'):
            #logging.info('=-------LOTSHIP_LOCTION--------')
            #logging.info(enn + " "+row[0] )
            if enn =='C' or enn =='KHNN' :
                dataDict['LOTSHIP_LOCTION'] = 'G'
                logging.info(enn)
            elif enn =='BT' or enn=='B':
                dataDict['LOTSHIP_LOCTION'] = 'N'
            elif enn =='FT' or enn=='F' or enn=='FS' or enn=='FSNT' or enn=='FSNN':
                dataDict['LOTSHIP_LOCTION'] = 'F'
            #logging.info(dataDict['LOTSHIP_LOCTION'])
            if enn[:2] =="BC" :
                dataDict['LOTSHIP_LOCTION'] = 'I'
            if dataDict['LOTSHIP_LOCTION'] is None:
                logging.info('L: ' + dataDict['LOTSHIP_LOCTION'])
                dataDict['LOTSHIP_LOCTION']=''
            dataDict['LOTSHIP_DATE'] = base.lotship(row[4]) if row[4] != " " else "ZZ"
            dataDict['OGA01'] = row[0]
            dataDict['commodity'] =  row[5]
            dataDict['specification'] = row[6]
            dataDict['OGA01_1'] = row[7]
            dataDict['OGA092'] = row[4]
            dataLsit.append(dataDict)
            
        except:
            pass
    return JsonResponse(dataLsit, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')


@csrf_exempt
def pickListcas(request):
    pf, columns = KR_PickForm.PickForm().get2()
    column = [row[0] for row in columns]
    pf_db = pd.DataFrame(np.array(pf), columns=column)

    smf = KR_SMfactor.SMfactor()
    en = request.POST['en']
    
    smf2, columns = smf.get2()
    column = [row[0] for row in columns]
    smf_db = pd.DataFrame(np.array(smf2), columns=column)

    data, columns = model.pickListcas(en)
    
    dataLsit = list()
    for row in data:
        try:
           
            logging.info(row)
            dataDict = dict()
            dataDict['FUNC'] = "A"
            dataDict['SAOUT_NO'] = row[0][10:]
            dataDict['PR_NO'] = row[1]
            
            
            dataDict['SAOUTTmany'] = "%04d" % (row[2]) if row[2] != None else 0
            dataDict['HEIRSHIP'] = row[3] if row[3] != None else "1A"
            #KV PickForm 必須件資料 ....
            dataDict['FORM_NO'] = pf_db[pf_db['PF02'] == row[0][:5]]['PF01'].values[0]
            
            #if base.lotship_s8(row[4]) !='B':
            #    dataDict['LOTSHIP_LOCTION'] = smf_db[smf_db["tt_facno"]==base.lotship_s8(row[4])]["barcode_en"].values
            #    dataDict['LOTSHIP_LOCTION'] = dataDict['LOTSHIP_LOCTION'][0] if dataDict['LOTSHIP_LOCTION'] else '1Z'
                
            enn = row[4][6:]
            #bct = row[4][-3:]
            #b1=''
            #if(bct=='BCT'):
            #    b1='(綠標)'
            
            if enn =='BT' or enn=='B':
                dataDict['LOTSHIP_LOCTION'] = 'N'
            if enn =='C' or enn =='KHNN' :
                dataDict['LOTSHIP_LOCTION'] = 'G'
            elif enn =='Y' or enn=='KYNN':
                dataDict['LOTSHIP_LOCTION'] = 'KYNN'
            else:
                dataDict['LOTSHIP_LOCTION'] = enn
            if enn[:2] =="BC" or enn[:2] =="YC" or enn[:1] == "Y":
                dataDict['LOTSHIP_LOCTION'] = 'I'
            if dataDict['LOTSHIP_LOCTION'] is None:
                logging.info('L: ' + dataDict['LOTSHIP_LOCTION'])
                dataDict['LOTSHIP_LOCTION']=''
            logging.info('------------------87----------------------')
            dataDict['LOTSHIP_DATE'] = base.lotship(row[4]) if row[4] != " " else "ZZ"
            dataDict['OGA01'] = row[0]
            dataDict['commodity'] =  row[5]
            dataDict['specification'] = row[6]
            dataDict['OGA01_1'] = row[7]
            
            dataLsit.append(dataDict)
            
        except:
            pass
        
    return JsonResponse(dataLsit, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')


@csrf_exempt
def insertBarcode(request):
    if request.method == 'GET':
        return JsonResponse('false', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    if (request.POST.get('data') != '[]'):
        en = request.POST['en']
        logging.info('Start PDA Upload insertBarcode')
        logging.info(request.POST['data'])
        datalist = json.loads(request.POST['data'])
        log = KR_TaskLog.TaskLog()
        log.TL01 = programName
        log.TL04 = request.POST['user'] if 'user' in dict(request.POST) else "Administrator" #暫時判斷，等掃描器更新後即可移除判斷
        log.creatLog()

        thread = threading.Thread(target=insertScan, args=(en,datalist,log.TL02,log.TL04))
        thread.start()
        logging.info('Data upload completed!')
    return JsonResponse('true', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

def insertScan(en,data,ITF01,user):
    logging.info('199 insertScan')
    en = en
    datalist = data
    smf = KR_SMfactor.SMfactor()
    if en=="C10023":
        barcode_en="Y"
    else:
        barcode_en = smf.get_en2(en)[0]['barcode_en']

    itfm = KR_ITFILE_M.ITFILE_M()
    itfm.FACTORY_NO = barcode_en
    itfm.USERNO = user
    itfm.UP_DATE = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
    itfm.ITF01 = ITF01
    itfm.creat()
    logging.info('211')
    itfd = KR_ITFILE_D_DAO.ITFILE_D_DAO()
    itfd.ISEQ = itfm.get()[0].get('ISEQ')
    itfd.DSEQ = 0
    itfd.CR_USERNO = en
    itfd.FUNC = "A"
    itfd.NDATE = time.strftime("%Y/%m/%d", time.localtime())
    itfd.ITF03 = ""
    itfd.ITF04 = None

    #data = list()
    parameter = list()
    for row in datalist:
        itfd.ITF02 = row['formCode']
        if itfd.ITF04 != row['formCode'] and 'formCode2' in row:
            itfd.ITF04 = row['formCode2']
            data, columns = itfd.checkStatus()
        if not data or not 'formCode2' in row:
            itfd.DSEQ += 1
            itfd.DOC_TYPE = row['FORM_NO']
            itfd.DOCNO = row['SAOUT_NO']
            itfd.BARCODE = row['barcode']
            itfd.SPEC = row['barcode'][18:]
            itfd.ITF03 = row['createUser'] if 'createUser' in row else None
            itfd.up_del()

            parameter.append((
                itfd.ISEQ,
                itfd.DSEQ,
                itfd.FUNC,
                itfd.DOCNO,
                itfd.BARCODE,
                itfd.NDATE,
                itfd.CR_USERNO,
                itfd.SPEC,
                itfd.DOC_TYPE,
                None,
                itfd.ITF02,
                itfd.ITF03,
                itfd.ITF04,
            ))
        #itfd.creat()
    itfd.creatDAO(parameter)
    logging.info('254')
    result ={"en":en,"data": datalist}
    json_string = json.dumps(result, ensure_ascii=False)
    if datalist :
        padfile = "D:\\python\\PDAupload\\" + datalist[0].get('createUser')  +"-" + datetime.datetime.now().strftime("%Y%m%d%H%M%S%f") + ".log"
    else: 
        padfile = "D:\\python\\PDAupload\\admin-" + datetime.datetime.now().strftime("%Y%m%d%H%M%S%f") +".log"
    with open(padfile, "w", encoding="utf-8") as file:
        file.write(json_string)    
    #writing backup data 
    itfd.creatDAOBackup(parameter)


@csrf_exempt
def SC_User(request):
    data = model.QSC_User()
    return JsonResponse(data, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

@csrf_exempt
def USC_User(request):
    data = model.USC_User()
    return JsonResponse(data, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    
@csrf_exempt
def Pbarcode(request):
    logging.info('--------------------------Pbarcode---------------------')
    data = model.pbarcode()
    logging.info(data)
    return JsonResponse(data, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

@csrf_exempt
def Factor(request):
    data = model.QFactor()
    return JsonResponse(data, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

@csrf_exempt
def UFactor(request):
    data = model.UFactor()
    return JsonResponse(data, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')