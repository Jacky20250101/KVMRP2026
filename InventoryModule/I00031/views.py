from django.shortcuts import render, HttpResponse
from django.http import JsonResponse
import json, threading, time, datetime
import numpy as np
import pandas as pd
import logging
import xml.etree.ElementTree as ET

from main.views import user_require
from model import KR_SMfactor, KV_PickCargo, KV_IMN_FILE
# from model import KR_ITFILE_D
from model import KR_PickForm, KV_OGA_FILE
from model import KV_IMM_FILE, KR_TaskLog, KR_SMbarcode01
from model import KR_SAGOOD, KV_GEN_FILE, KV_GED_FILE
from model import KV_OAC_FILE, KV_OCC_FILE, KV_IMA_FILE
from model import KR_SAGOODdatail
from I00031 import model
from I00031.models import KR_ITFILE_D_DAO

# Create your views here.

programName = 'I00031'
log_filename = 'I00031-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\python\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')


# lock = threading.Lock()
# semaphore = threading.Semaphore(3)#限制一次只能有3個threading

# 網站入口
@user_require
def main(request):
    if request.method == 'GET':
        return render(request, 'I00031/main.html')


# PDA upload資料
def pdadata(request):
    qdate = request.POST.get('date')
    #result = model.pdadata(qdate)
    en = request.POST.get('en')
    ben ="'D'"
    if en == "N" or en =="I":
        ben = "'N','I'"
    elif en == "Y" or en =="G":
        ben = "'" + en +"'"
    result = model.pdadata(qdate,ben)
    
    if result is None:
        result = list()
    return JsonResponse(result,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
    
def PickLabel(request):
    logging.info('------------------PickLabel------------------')
    OGA01 =  request.POST.get('OGA01',None) 
    logging.info(OGA01)
    if OGA01 ==None :
        return JsonResponse(list(),safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')


    
    result = model.PickLabel(OGA01)
    if result is None:
        result = list()
    return JsonResponse(result,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
    
def PickOGB(request):
    logging.info('------------------PickOGB001------------------')
    OGA01 =  request.POST.get('OGA01',None) 
    logging.info(OGA01)
    if OGA01 == None :
        return JsonResponse(list(),safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')

    result = model.PickOGB(OGA01)
    if result is None:
        result = list()
    return JsonResponse(result,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')

def pickdata(request):
    if request.POST.get('en') == '':
        return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    smf = KR_SMfactor.SMfactor()
    smf.barcode_en = request.POST.get('en')
    en = smf.get_en()[0]['en']
    pc = KV_PickCargo.PickCargo()
    pc.oga41 = en
    pc.oga69 = request.POST.get('date')
    dict_q = pc.get2()
    #logging.info('en:' + en[2:3])
    
    picklist = list()

    itfd = KR_ITFILE_D_DAO.ITFILE_D_DAO()
    itfd.beh_no = request.POST.get('en')

    # 揀貨資料
    picks, columns = itfd.get_amount2()
    column = [row[0] for row in columns]
    picks_db = pd.DataFrame(np.array(picks), columns=column) if picks else pd.DataFrame()

    # 調撥資料
    logging.info('en:' + en)
    imn = KV_IMN_FILE.IMN_FILE()
    imn.IMMUD13 = request.POST.get('date')
    imn.TA_IMM001 = en
    #if en=="C100023":
    #    imn2, columns = imn.get23()
    #else:
    imn2, columns = imn.get2()
    
    
    column = [row[0] for row in columns]
    imn_db = pd.DataFrame(np.array(imn2), columns=column) if imn2 else pd.DataFrame()
    
    imn3, columns = imn.get3()
    column = [row[0] for row in columns]
    imn_db3 = pd.DataFrame(np.array(imn3), columns=column) if imn3 else pd.DataFrame()
    
    # TT單號轉換
    pf = KR_PickForm.PickForm()
    pf2, columns = KR_PickForm.PickForm().get2()
    column = [row[0] for row in columns]
    pf_db = pd.DataFrame(np.array(pf2), columns=column)
    logging.info('----------0819picks_db---------')
    logging.info(picks_db)
    
    for row in dict_q:
        logging.info('org01:' + row['OGA01'])
        pf.PF02 = row['OGA01'][0:5]
        totalpics=0
        pf.PF01 = pf_db[pf_db['PF02'] == row['OGA01'][0:5]]['PF01'].values[0]
        if not picks_db.empty:
            amount = picks_db[(picks_db['DOC_TYPE'] == pf.PF01) & (picks_db['DOCNO'] == row['OGA01'][10:])][
                'amount'].values.astype(np.float)
            amount = {'amount': amount.sum()} if amount else {'amount': 0}
            
            # 客戶調撥單查詢
            imn.IMN01 = row['OGA01']
            if not imn_db.empty:
                
                # 加總客戶調撥單
                IMNUD06 = imn_db[imn_db['IMN01'] == row['OGA01']]['IMNUD06'].values
                logging.info('-----IMNUD06------------')
                logging.info(IMNUD06)
                for r in IMNUD06:
                    pf.PF02 = r[0:5]
                    pf.PF01 = pf_db[pf_db['PF02'] == r[0:5]]['PF01'].values[0]
                    amount_i = picks_db[(picks_db['DOC_TYPE'] == pf.PF01) & (picks_db['DOCNO'] == r[10:])][
                        'amount'].values.astype(np.float)
                    amount['amount'] += amount_i.sum() if amount_i else 0
                IMM03 = imn_db[imn_db['IMN01'] == row['OGA01']]['IMM03'].values
                IMM04 = imn_db[imn_db['IMN01'] == row['OGA01']]['IMM04'].values
                #logging.info('-------------------')
                #logging.info(imn_db)
                #logging.info('-------------------')
                #i03=''
                #i04=''
                #for k in IMM03:
                #    i03 = k
                #    break
                #for f in IMM04:
                #    i04 = f
                #    break
                
                #if i03=='Y' and i04 =='Y':
                #    row['OGA02'] = str('<font color="DarkRed" title="TT已過帳"><b>') + row['OGA02'] + str('</b></font>')
            if not imn_db3.empty:
                pics = imn_db3[imn_db3['IMN01'] == row['OGA01']]['IMNUD10'].values
                
                for r in pics:
                    ppint = r if r != None else 0
                    totalpics += int(ppint)
            row['PICS'] = totalpics
        else:
            amount = {'amount': 0}
            
        if row['IMM03'] =='Y':
                    row['OGA02'] = str('<font color="DarkRed" title="TT已過帳"><b>') + row['OGA02'] + str('</b></font>')
        if amount['amount'] > 0:
            row.update(amount)
            picklist.append(row)
   
    return JsonResponse(picklist, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')


# 明細資料
def PickDate_s(request):
    if request.POST.get('OGA01') is None:
        return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    datalist = PickDateList(request)
    return JsonResponse(datalist, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')


def exit(request):
    if request.POST.get('pickdata') == '[]':
        return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    itfd = KR_ITFILE_D_DAO.ITFILE_D_DAO()
    pf = KR_PickForm.PickForm()
    imn = KV_IMN_FILE.IMN_FILE()

    log = KR_TaskLog.TaskLog()
    log.TL01 = programName
    log.TL04 = request.user
    log.creatLog()
    ben = request.POST.get('en')
    itfd.beh_no = ben
    itfd.ITF01 = log.TL02
    itfd.UP_DATE = (datetime.datetime.now()).strftime("%Y-%m-%d %H:%M:%S")
    pickdata = json.loads(request.POST.get('pickdata'))

    j = 0
    threads = []
    for row in pickdata:
        OGA01 = row['OGA01']

        pf.PF02 = OGA01[0:5]
        pf.PF01 = pf.get()[0].get('PF01')

        itfd.DOC_TYPE = pf.PF01
        itfd.DOCNO = OGA01[10:]
        itfd.IM_SANO1 = OGA01
        itfd.STATUS = 'E'
        itfd.up_PickCargo()

        KV_OGA_FILE.OGA_FILE().up_OGAUD02(OGA01, 'C')
        KV_IMM_FILE.IMM_FILE().up_IMM09(OGA01, 'C')

        imn.IMN01 = OGA01
        IMNUD06 = imn.get()
        for i in IMNUD06:
            pf.PF02 = i['IMNUD06'][0:5]
            pf.PF01 = pf.get()[0].get('PF01')
            itfd.DOC_TYPE = pf.PF01
            itfd.DOCNO = i['IMNUD06'][10:]
            itfd.up_PickCargo()
        # 更新庫存
        if ben=="N" or ben=="I":
            model.up_warehouseIN(OGA01, itfd.beh_no, log.TL02)
        else:
            model.up_warehouse(OGA01, itfd.beh_no, log.TL02)
        threads.append(UpWarehouse(OGA01, itfd.beh_no, log.TL02))
        threads[j].start()
        j = j + 1

        # thread = threading.Thread(target=upWarehouse, args=(OGA01, itfd.beh_no, log.TL02))
        # thread.start()
        # 每0.5秒產生一個thread
        time.sleep(0.5)
    for x in range(len(threads)):
        threads[x].join()

    # 單一筆的時候處理太快了，會造成遠短螢幕鎖定失效
    # if len(threads) < 2:
    #    time.sleep(0.5)
    return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')


class UpWarehouse(threading.Thread):
    def __init__(self, form, site, logform):
        super().__init__()
        self.form = form
        self.site = site
        self.logform = logform

    def run(self):
        smf = KR_SMfactor.SMfactor()
        smf.barcode_en = self.site
        SM_no = smf.get_en()[0]['SM_no']

        itfd = KR_ITFILE_D_DAO.ITFILE_D_DAO()
        sm = KR_SMbarcode01.SMbarcode()
        itfd.IM_SANO1 = self.form
        itfd.beh_no = self.site

        sm.beh_no = self.site
        sm.IM_SANO1 = itfd.IM_SANO1
        sm.SMB01 = self.logform
        # 檢查出貨標籤數量是否異常，沒有的話就複製生產資料，但排除被刪除的生產資料
        # 東峰、巨立排除自動新增規則
        if self.site != 'D' and self.site != 'H':
            for r in model.get_SM_warehouse(self.site, self.form):
                sm.BARCODE = r['BARCODE']
                sm.in_warehouse()
                sm.up_warehouse_A()

        Pack = model.countBarcode(self.form)
        Pack = Pack[0]['countBarcode'] if Pack else 0

        p_sagood = KR_SAGOOD.SAGOOD()
        if itfd.IM_SANO1[1:2] == 'M':
            imm = KV_IMM_FILE.IMM_FILE().get(itfd.IM_SANO1)[0]
            p_sagood.FA_no = imm['TA_IMM002']
            p_sagood.SALES_name = KV_GEN_FILE.GEN_FILE().get(imm['IMM16'])
            p_sagood.SALES_name = p_sagood.SALES_name[0]['GEN02'] if p_sagood.SALES_name else None
            p_sagood.SENDclub = KV_GED_FILE.GED_FILE().get(imm['TA_IMM003'])
            p_sagood.SENDclub = p_sagood.SENDclub[0]['GED02'] if p_sagood.SENDclub else None
            p_sagood.SENDcluber = KV_GEN_FILE.GEN_FILE().get(imm['TA_IMM004'])
            p_sagood.SENDcluber = p_sagood.SENDcluber[0]['GEN02'] if p_sagood.SENDcluber else None
            p_sagood.SENDcluber2 = KV_GEN_FILE.GEN_FILE().get(imm['TA_IMM005'])
            p_sagood.SENDcluber2 = p_sagood.SENDcluber2[0]['GEN02'] if p_sagood.SENDcluber2 else None
            p_sagood.SENDcluber3 = KV_GEN_FILE.GEN_FILE().get(imm['TA_IMM011'])
            p_sagood.SENDcluber3 = p_sagood.SENDcluber3[0]['GEN02'] if p_sagood.SENDcluber3 else None
            p_sagood.arrival1 = KV_OAC_FILE.OAC_FILE().get(imm['TA_IMM010'])
            p_sagood.arrival1 = p_sagood.arrival1[0]['OAC02'] if p_sagood.arrival1 else None
            occ = KV_OCC_FILE.OCC_FILE().get(imm['TA_IMM002'])
            occ = occ[0] if occ else dict()
            p_sagood.FA_sname = occ['OCC02']
            p_sagood.FA_TEL1 = occ['OCC261']
            p_sagood.FA_ADD2 = occ['OCC241']
        else:
            oga = KV_OGA_FILE.OGA_FILE().get(itfd.IM_SANO1)[0]
            p_sagood.FA_no = oga['OGA04']
            p_sagood.SALES_name = KV_GEN_FILE.GEN_FILE().get(oga['OGA14'])
            p_sagood.SALES_name = p_sagood.SALES_name[0]['GEN02'] if p_sagood.SALES_name else None
            p_sagood.SENDclub = KV_GED_FILE.GED_FILE().get(oga['OGA43'])
            p_sagood.SENDclub = p_sagood.SENDclub[0]['GED02'] if p_sagood.SENDclub else None
            p_sagood.SENDcluber = KV_GEN_FILE.GEN_FILE().get(oga['OGAUD03'])
            p_sagood.SENDcluber = p_sagood.SENDcluber[0]['GEN02'] if p_sagood.SENDcluber else None
            p_sagood.SENDcluber2 = KV_GEN_FILE.GEN_FILE().get(oga['OGAUD04'])
            p_sagood.SENDcluber2 = p_sagood.SENDcluber2[0]['GEN02'] if p_sagood.SENDcluber2 else None
            p_sagood.SENDcluber3 = KV_GEN_FILE.GEN_FILE().get(oga['TA_OGA007'])
            p_sagood.SENDcluber3 = p_sagood.SENDcluber3[0]['GEN02'] if p_sagood.SENDcluber3 else None
            p_sagood.arrival1 = KV_OAC_FILE.OAC_FILE().get(oga['OGA42'])
            p_sagood.arrival1 = p_sagood.arrival1[0]['OAC02'] if p_sagood.arrival1 else None
            p_sagood.arrival2 = KV_OAC_FILE.OAC_FILE().get(oga['TA_OGA006'])
            p_sagood.arrival2 = p_sagood.arrival2[0]['OAC02'] if p_sagood.arrival2 else None
            occ = KV_OCC_FILE.OCC_FILE().get(oga['OGA04'])
            occ = occ[0] if occ else dict()
            p_sagood.FA_sname = occ['OCC02']
            p_sagood.FA_TEL1 = occ['OCC261']
            p_sagood.FA_ADD2 = occ['OCC241']

        p_sagood.SAGOOD_no = itfd.IM_SANO1
        p_sagood.SAGOODdate = time.strftime("%Y/%m/%d", time.localtime())
        p_sagood.SAOUT_NO = itfd.IM_SANO1
        p_sagood.CAR_NO = None
        p_sagood.ORDER_NO = itfd.IM_SANO1
        p_sagood.DELmoney = 0
        p_sagood.GOODtmoney = 0
        p_sagood.TAKEtmoney = 0
        p_sagood.DTOTmoney = 0
        p_sagood.TAKE_NO = None
        p_sagood.TAKEdel = None
        p_sagood.GOODTAXno = "否"
        p_sagood.ACCsub_no = None
        p_sagood.GOODprint = "N"
        p_sagood.TAKEprint = None
        p_sagood.CHINGtake = None
        p_sagood.FA_snameBox = 0
        p_sagood.GOODboxT = Pack
        p_sagood.GETproduct = 0
        p_sagood.PAYgetT = 0
        p_sagood.DISCountT = 0
        p_sagood.SENDdate = (datetime.datetime.now() + datetime.timedelta(days=1)).strftime("%Y/%m/%d")
        p_sagood.GOODprint1 = 0
        p_sagood.PRINTtime = None
        p_sagood.GOODcash = 0
        p_sagood.SM_no = SM_no
        p_sagood.RECPAYno = None
        p_sagood.pick_no = itfd.IM_SANO1[10:]
        p_sagood.ttform_no = itfd.IM_SANO1
        p_sagood.creat()

        ShowDetail(self.form, self.site)

        seq_no = 0
        p_sagooddetail = KR_SAGOODdatail.SAGOODdatail()
        ima = KV_IMA_FILE.IMA_FILE()

        ls = model.ToDoList1(self.form)
        details = list()
        for row in ls:
            ima.IMA01 = row['pr_no']
            ima_db = ima.get()[0]
            seq_no += 1
            p_sagooddetail.SAGOOD_no = self.form
            p_sagooddetail.SAOUTlink = self.form[:8]
            p_sagooddetail.AT_LINK = self.form[:8]
            p_sagooddetail.PR_CLASS = ima_db['IMA06']
            p_sagooddetail.ACC_NO = seq_no
            p_sagooddetail.PR_NO = row['pr_no']
            p_sagooddetail.PR_NAME = row['pr_name']
            p_sagooddetail.ORDERpmany = 0
            p_sagooddetail.GOODboxmany = row['pr_pack']
            p_sagooddetail.GOODmany = row['pr_okw']
            p_sagooddetail.PR_CENT = ima_db['IMA25']
            p_sagooddetail.PR_PACKmany = row['pr_pack']
            p_sagooddetail.PR_PACKcent = ima_db['IMA907']
            p_sagooddetail.GOODprice = 0
            p_sagooddetail.GOOD_pricetk = "否"
            p_sagooddetail.GOOD_mycent = ima_db['IMA908']
            p_sagooddetail.TAKEmoney = 0
            p_sagooddetail.GOODmoney = 0
            p_sagooddetail.GDELmoney = 0
            p_sagooddetail.GOODover = ""
            p_sagooddetail.PRINTprice = 0
            p_sagooddetail.SAOUT_NO = self.form
            p_sagooddetail.PAYget = 0
            p_sagooddetail.DISCount = 0
            p_sagooddetail.GOODbox = row['pr_pack']
            p_sagooddetail.heirship = row['heirship']
            row =(self.form,self.form[:8],self.form[:8],ima_db['IMA06'],seq_no,row['pr_no'],row['pr_name'],0,row['pr_pack'],row['pr_okw'],ima_db['IMA25'],row['pr_pack'],ima_db['IMA907'],0,"否",ima_db['IMA908'],0,0,0,"",0,self.form,0,0,row['pr_pack'],row['heirship'])
            details.append(row)
        p_sagooddetail.Barchcreat(details)


def upWarehouse(form, site, logform):
    # semaphore.acquire()
    smf = KR_SMfactor.SMfactor()
    smf.barcode_en = site
    SM_no = smf.get_en()[0]['SM_no']

    itfd = KR_ITFILE_D_DAO.ITFILE_D_DAO()
    sm = KR_SMbarcode01.SMbarcode()
    itfd.IM_SANO1 = form
    itfd.beh_no = site

    sm.beh_no = site
    sm.IM_SANO1 = itfd.IM_SANO1
    sm.SMB01 = logform
    # 檢查出貨標籤數量是否異常，沒有的話就複製生產資料，但排除被刪除的生產資料
    # 東峰、巨立排除自動新增規則
    if site != 'D' and site != 'H':
        for r in model.get_SM_warehouse(site, form):
            sm.BARCODE = r['BARCODE']
            sm.in_warehouse()
            sm.up_warehouse_A()

    Pack = model.countBarcode(form)
    Pack = Pack[0]['countBarcode'] if Pack else 0

    p_sagood = KR_SAGOOD.SAGOOD()
    if itfd.IM_SANO1[1:2] == 'M':
        imm = KV_IMM_FILE.IMM_FILE().get(itfd.IM_SANO1)[0]
        p_sagood.FA_no = imm['TA_IMM002']
        p_sagood.SALES_name = KV_GEN_FILE.GEN_FILE().get(imm['IMM16'])
        p_sagood.SALES_name = p_sagood.SALES_name[0]['GEN02'] if p_sagood.SALES_name else None
        p_sagood.SENDclub = KV_GED_FILE.GED_FILE().get(imm['TA_IMM003'])
        p_sagood.SENDclub = p_sagood.SENDclub[0]['GED02'] if p_sagood.SENDclub else None
        p_sagood.SENDcluber = KV_GEN_FILE.GEN_FILE().get(imm['TA_IMM004'])
        p_sagood.SENDcluber = p_sagood.SENDcluber[0]['GEN02'] if p_sagood.SENDcluber else None
        p_sagood.SENDcluber2 = KV_GEN_FILE.GEN_FILE().get(imm['TA_IMM005'])
        p_sagood.SENDcluber2 = p_sagood.SENDcluber2[0]['GEN02'] if p_sagood.SENDcluber2 else None
        p_sagood.SENDcluber3 = KV_GEN_FILE.GEN_FILE().get(imm['TA_IMM011'])
        p_sagood.SENDcluber3 = p_sagood.SENDcluber3[0]['GEN02'] if p_sagood.SENDcluber3 else None
        p_sagood.arrival1 = KV_OAC_FILE.OAC_FILE().get(imm['TA_IMM010'])
        p_sagood.arrival1 = p_sagood.arrival1[0]['OAC02'] if p_sagood.arrival1 else None
        occ = KV_OCC_FILE.OCC_FILE().get(imm['TA_IMM002'])
        occ = occ[0] if occ else dict()
        p_sagood.FA_sname = occ['OCC02']
        p_sagood.FA_TEL1 = occ['OCC261']
        p_sagood.FA_ADD2 = occ['OCC241']
    else:
        oga = KV_OGA_FILE.OGA_FILE().get(itfd.IM_SANO1)[0]
        p_sagood.FA_no = oga['OGA04']
        p_sagood.SALES_name = KV_GEN_FILE.GEN_FILE().get(oga['OGA14'])
        p_sagood.SALES_name = p_sagood.SALES_name[0]['GEN02'] if p_sagood.SALES_name else None
        p_sagood.SENDclub = KV_GED_FILE.GED_FILE().get(oga['OGA43'])
        p_sagood.SENDclub = p_sagood.SENDclub[0]['GED02'] if p_sagood.SENDclub else None
        p_sagood.SENDcluber = KV_GEN_FILE.GEN_FILE().get(oga['OGAUD03'])
        p_sagood.SENDcluber = p_sagood.SENDcluber[0]['GEN02'] if p_sagood.SENDcluber else None
        p_sagood.SENDcluber2 = KV_GEN_FILE.GEN_FILE().get(oga['OGAUD04'])
        p_sagood.SENDcluber2 = p_sagood.SENDcluber2[0]['GEN02'] if p_sagood.SENDcluber2 else None
        p_sagood.SENDcluber3 = KV_GEN_FILE.GEN_FILE().get(oga['TA_OGA007'])
        p_sagood.SENDcluber3 = p_sagood.SENDcluber3[0]['GEN02'] if p_sagood.SENDcluber3 else None
        p_sagood.arrival1 = KV_OAC_FILE.OAC_FILE().get(oga['OGA42'])
        p_sagood.arrival1 = p_sagood.arrival1[0]['OAC02'] if p_sagood.arrival1 else None
        p_sagood.arrival2 = KV_OAC_FILE.OAC_FILE().get(oga['TA_OGA006'])
        p_sagood.arrival2 = p_sagood.arrival2[0]['OAC02'] if p_sagood.arrival2 else None
        occ = KV_OCC_FILE.OCC_FILE().get(oga['OGA04'])
        occ = occ[0] if occ else dict()
        p_sagood.FA_sname = occ['OCC02']
        p_sagood.FA_TEL1 = occ['OCC261']
        p_sagood.FA_ADD2 = occ['OCC241']

    p_sagood.SAGOOD_no = itfd.IM_SANO1
    p_sagood.SAGOODdate = time.strftime("%Y/%m/%d", time.localtime())
    p_sagood.SAOUT_NO = itfd.IM_SANO1
    p_sagood.CAR_NO = None
    p_sagood.ORDER_NO = itfd.IM_SANO1
    p_sagood.DELmoney = 0
    p_sagood.GOODtmoney = 0
    p_sagood.TAKEtmoney = 0
    p_sagood.DTOTmoney = 0
    p_sagood.TAKE_NO = None
    p_sagood.TAKEdel = None
    p_sagood.GOODTAXno = "否"
    p_sagood.ACCsub_no = None
    p_sagood.GOODprint = "N"
    p_sagood.TAKEprint = None
    p_sagood.CHINGtake = None
    p_sagood.FA_snameBox = 0
    p_sagood.GOODboxT = Pack
    p_sagood.GETproduct = 0
    p_sagood.PAYgetT = 0
    p_sagood.DISCountT = 0
    p_sagood.SENDdate = (datetime.datetime.now() + datetime.timedelta(days=1)).strftime("%Y/%m/%d")
    p_sagood.GOODprint1 = 0
    p_sagood.PRINTtime = None
    p_sagood.GOODcash = 0
    p_sagood.SM_no = SM_no
    p_sagood.RECPAYno = None
    p_sagood.pick_no = itfd.IM_SANO1[10:]
    p_sagood.ttform_no = itfd.IM_SANO1
    p_sagood.creat()

    ShowDetail(form, site)

    seq_no = 0
    p_sagooddetail = KR_SAGOODdatail.SAGOODdatail()
    ima = KV_IMA_FILE.IMA_FILE()

    ls = model.ToDoList1(form)
    for row in ls:
        ima.IMA01 = row['pr_no']
        ima_db = ima.get()[0]
        seq_no += 1
        p_sagooddetail.SAGOOD_no = form
        p_sagooddetail.SAOUTlink = form[:8]
        p_sagooddetail.AT_LINK = form[:8]
        p_sagooddetail.PR_CLASS = ima_db['IMA06']
        p_sagooddetail.ACC_NO = seq_no
        p_sagooddetail.PR_NO = row['pr_no']
        p_sagooddetail.PR_NAME = row['pr_name']
        p_sagooddetail.ORDERpmany = 0
        p_sagooddetail.GOODboxmany = row['pr_pack']
        p_sagooddetail.GOODmany = row['pr_okw']
        p_sagooddetail.PR_CENT = ima_db['IMA25']
        p_sagooddetail.PR_PACKmany = row['pr_pack']
        p_sagooddetail.PR_PACKcent = ima_db['IMA907']
        p_sagooddetail.GOODprice = 0
        p_sagooddetail.GOOD_pricetk = "否"
        p_sagooddetail.GOOD_mycent = ima_db['IMA908']
        p_sagooddetail.TAKEmoney = 0
        p_sagooddetail.GOODmoney = 0
        p_sagooddetail.GDELmoney = 0
        p_sagooddetail.GOODover = ""
        p_sagooddetail.PRINTprice = 0
        p_sagooddetail.SAOUT_NO = form
        p_sagooddetail.PAYget = 0
        p_sagooddetail.DISCount = 0
        p_sagooddetail.GOODbox = row['pr_pack']
        p_sagooddetail.heirship = row['heirship']
        p_sagooddetail.creat()
    # semaphore.release()


def ShowDetail(form, site):
    pf, columns = KR_PickForm.PickForm().get2()
    column = [row[0] for row in columns]
    pf_db = pd.DataFrame(np.array(pf), columns=column)

    #ShowDatas, columns = model.ToGroupList(form, site)
    #column = [row[0] for row in columns]
    #ShowData_db = pd.DataFrame(np.array(ShowDatas), columns=column) if ShowDatas else pd.DataFrame()

    smf, columns = KR_SMfactor.SMfactor().get2()
    column = [row[0] for row in columns]
    smf_db = pd.DataFrame(np.array(smf), columns=column) if smf else pd.DataFrame()
    SM_no = smf_db[smf_db['barcode_en'] == site]['SM_no'].values[0]
    model.imsatempDel(form, SM_no)

    Docno = form[10:]

    ima = KV_IMA_FILE.IMA_FILE()
    if form[1:2] == 'M':
        imm = KV_IMM_FILE.IMM_FILE().get(form)
        oga02 = imm[0]['IMM02']
    else:
        oga = KV_OGA_FILE.OGA_FILE().get(form)
        oga02 = oga[0]['OGA02']

    try:
        insimsatemp = model.ToGroupList(form, site,oga02)
    #66.125
        logging.info('---526 ShowDetail----')
        #insimsatemp = model.ToGroupList125(form, site,oga02)
    except Exception as ex:
            logging.info(ex)
    p_imsatemp = list()
    
    imn = KV_IMN_FILE.IMN_FILE()
    imn.IMN01 = form
    logging.info('---545 ShowDetail--Insimsatemp1-')
    IMNUD06 = imn.get()
    logging.info(IMNUD06)
    n_imsatemp = list()
    logging.info('559')
    root = ET.Element("IMNlist")
    logging.info('561')
    for r in IMNUD06:  
        item = ET.SubElement(root, "Item")
        imn01 = ET.SubElement(item, "imn01")
        imn01.text = form
        imnud06 = ET.SubElement(item, "imnud06")
        imnud06.text = str(r['IMNUD06']) if r['IMNUD06'] is not None else ""
        
    xml_string = ET.tostring(root, encoding="unicode")
    logging.info('574')
    logging.info(xml_string)
    #37.4
    insimsatemp1 = model.Insimsatemp1(form, site,oga02,xml_string)

def checkPick(request):
    html = """
        <div class="row">
            <div class="col-md-6">
            <table class="table">
            <thead class="thead-dark">
                <th>料號</th>
                <th>批號</th>
                <th>出貨重量</th>
                <th>標籤數量</th>
                <th>標籤單位</th>
            </thead>
            <tbody>
    """
    ttoutlist = list()
    plist = list()
    pk1 = list()
    oga01 = request.POST['OGA01']
    
    ttoutlist = model.ToDoList_s(oga01)
    plist = PickDateList(request)
    #logging.info('ttoutlist')
    #logging.info(ttoutlist)
    #logging.info('plist')
    #logging.info(plist)
    
    for pp in plist:
        for item in ttoutlist:
            ff=checkLotno(item['OGB092'],pp['lotNo'])
            #if pp['lotNo'][:4]==item['OGB092'][:4] and item['OGB092'][-2:]=='BT' and pp['lotNo'][-1:]=='B':
            #    ff='Y'
            if pp['PR_NO']==item['OGB04'] and (pp['lotNo']==str(item['OGB092']) or ff=='Y') and str(item['OGBUD08'])==str(pp['amount']) and item['OGBUD02'] ==pp['PR_SIZE'] and item['FLG']=='T' :
                item['FLG']='<font color="red">  <b>OK</b></font>'
                break
    msg1 = ''
    pint=0
    Twet =0 
    qty1=0
    for row in ttoutlist:
        if row['OGBUD08'] is None:
            logging.info(row['OGB01'])
            qty1 =0
        else:
            qty1 =row['OGBUD08']
        pint += qty1
        Twet += row['OGB912']
        if str(row['FLG'])=='T':
            msg1 = ''
        else:
            msg1 = row['FLG']
        html += "<tr>"
        #html += "<td>" + str(row['OGB04']) +"<font color='red'>  <b>"+ str(row['FLG']) + "</b></font></td>"
        html += "<td>" + str(row['OGB04']) + str(msg1) + "</td>"
        html += "<td>" + str("" if row['OGB092'] is None else row['OGB092']) + "</td>"
        html += "<td>" + str("" if row['OGB912'] is None else row['OGB912']) + "</td>"
        html += "<td>" + str("" if row['OGBUD08'] is None else row['OGBUD08']) + "</td>"
        html += "<td>" + str("" if row['OGBUD02'] is None else row['OGBUD02']) + "</td>"
        html += "</tr>"
        
    #html += "<tr><td colspan=5><font color='red'> "+str(oga01)+ "共 <b>" + str(pint)+" </b>件 總重:"+ str(Twet)+" </font> </td></tr>"
    html += "<tr><td ><b><font color='red'>"+oga01+ "</font></b></td><td align='right' ><font color='red'><b>總重:</b></font></td><td><b>"+ "{:.2f}".format(Twet) +"</b></td> <td><b>"  + str(pint)+ "</b></font></td> <td></td></tr>"
    html += "</tbody></table>"
    html += "</div>"
    html += '<div class="col-md-6">'
    html += """
            <table class="table">
                <thead class="thead-dark">
                    <th>料號</th>
                    <th>批號</th>
                    <th>出貨重量</th>
                    <th>標籤數量</th>
                    <th>標籤單位</th>
                </thead>
            <tbody>
    """
    #logging.info('plist')
    #logging.info(plist)
    pint=0 
    #logging.info('ttoutlist')
    #logging.info(ttoutlist)
    Twet =0 
    for item in ttoutlist:
        ctt=0
        for pp in plist:
            ff=checkLotno(item['OGB092'],pp['lotNo'])
            #if pp['lotNo'][:4]==item['OGB092'][:4] and item['OGB092'][-2:]=='BT' and pp['lotNo'][-1:]=='B':
            #    ff='Y'
            if pp['PR_NO']==item['OGB04'] and (pp['lotNo']==str(item['OGB092']) or ff=='Y') and item['OGBUD02'] ==pp['PR_SIZE'] and pp['FLG']=='' and str(item['OGBUD08'])==str(pp['amount']):
                #if str(item['OGBUD08'])==str(pp['amount']):
                pp['FLG']="<font color='red'>  <b>OK</b></font>"
                #else:
                #    pp['FLG']="<font color='LightSeaGreen'>  <b>Not yet!</b></font>"
                html += "<tr>"
                html += "<td>" + str(pp['PR_NO'])+ str(pp['FLG']) + "</td>"
                html += "<td>" + str("" if pp['lotNo'] is None else pp['lotNo']) + "</td>"
                html += "<td>" + str("" if pp['PR_OKW'] is None else pp['PR_OKW']) + "</td>"
                html += "<td>" + str("" if pp['amount'] is None else pp['amount']) + "</td>"
                html += "<td>" + str("" if pp['PR_SIZE'] is None else pp['PR_SIZE']) + "</td>"
                html += "</tr>"
                Twet += pp['PR_OKW']
                pint += pp['amount']
                ctt +=1
                break
                
        if ctt==0:
            html += "<tr><td colspan=5><font color='#DCD9D9'> Not found!</font></td></tr>"
            
    for pp in plist:
        if pp['FLG']=='' :
            html += "<tr>"
            html += "<td>" + str(pp['PR_NO']) + "</td>"
            html += "<td>" + str("" if pp['lotNo'] is None else pp['lotNo']) + "</td>"
            html += "<td>" + str("" if pp['PR_OKW'] is None else pp['PR_OKW']) + "</td>"
            html += "<td>" + str("" if pp['amount'] is None else pp['amount']) + "</td>"
            html += "<td>" + str("" if pp['PR_SIZE'] is None else pp['PR_SIZE']) + "</td>"
            html += "</tr>"
            Twet += pp['PR_OKW']
            pint += pp['amount']

    #html += "<tr><td colspan=5><font color='red'>PDA 上傳 <b>"+str(pint)+"</b> 件數 總重:"+ str(Twet)+"</font></td></tr>"
    html += "<tr><td ><b><font color='red'>PDA 上傳</font></b></td><td align='right' ><font color='red'><b>總重:</b></font></td><td><b>" +str(Twet) + "</b></font></td><td><b>"+ str(pint) +"</b></td><td></td></tr>"
    html += "</tbody></table>"
    html += "</div>"
    html += "</div>"
    return HttpResponse(html)

def checkLotno(ogblot,barcodelot): 
    
    olotno = ogblot[-4:]
    if olotno[:2] !='TF' and ogblot[-3:]=='BCT' :
        olotno = ogblot[-3:]

    #logging.info( olotno +' ogblot[-4:],olotno $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$ ogblot[4:]' +ogblot[4:])
    #logging.info('barcodelot[:4]' +  barcodelot[:4] + '  ogblot[:4]' + ogblot[:4] + '  olotno[:2] ' +  olotno[:2] + '  barcodelot[-2:] ' +  barcodelot[-2:]) 
    if barcodelot[:6]==ogblot[:6] and ogblot[-2:]=='BT' and barcodelot[-1:]=='B':
        return 'Y'
    elif barcodelot[:6]==ogblot[:6] and olotno[:2] == barcodelot[-2:] :
        return 'Y'
    return ''

def PickDateList(request):
    if request.POST.get('OGA01') is None:
        return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

    smf, columns = KR_SMfactor.SMfactor().get2()
    column = [row[0] for row in columns]
    smf_db = pd.DataFrame(np.array(smf), columns=column) if smf else pd.DataFrame()

    OGA01 = request.POST.get('OGA01')
    pf = KR_PickForm.PickForm()
    itfd = KR_ITFILE_D_DAO.ITFILE_D_DAO()
    
    imn = KV_IMN_FILE.IMN_FILE()

    pf.PF02 = OGA01[0:5]
    pf.PF01 = pf.get()[0].get('PF01')
    behno = request.POST.get('en')
    
    itfd.beh_no = request.POST.get('en')
    #if behno=='D' or behno=='F':
    #    picks, columns = itfd.get_PickCargo2()
    #else:
    #    picks, columns = itfd.get_PickCargoNI()
    itfd.OGA01 = OGA01
    itfd.DOCNO = OGA01[10:]
    picks, columns = itfd.get_PickCargo2()
    picks_column = [row[0] for row in columns]
    picks_db = pd.DataFrame(np.array(picks), columns=picks_column) if picks else pd.DataFrame()
    datalist = list()
    
    if not picks_db.empty:
        #logging.info(OGA01[10:])
        #logging.info(pf.PF01)
        pick = picks_db[(picks_db['DOC_TYPE'] == pf.PF01) & (picks_db['DOCNO'] == OGA01[10:])].values
        #logging.info('-------------------------pick----------------------------')
        #logging.info(pick)
        for row in pick:
            data = dict(zip(picks_column, row))
            #logging.info('data')
            #logging.info(data['en'])
            lotNo = data['date']
            findstr = data['PR_NAME'].find('碎肉')
            if data['lotno'] >'' :
                lotNo += data['lotno']
            elif data['USERIDS'] =='Y06' :
                lotNo +='KYNN'
            elif data['USERIDS'] =='C06' and findstr < 0 :
                lotNo +='BC'
            else :
                
                lotNo += smf_db[smf_db['barcode_en'] == data['en']]['tt_facno'].values[0]
            data['lotNo'] = lotNo
            data['form_code'] = OGA01
            datalist.append(data)

        imn.IMN01 = OGA01
        IMNUD06 = imn.get()

        for i in IMNUD06:
            pf.PF02 = i['IMNUD06'][0:5]
            pf.PF01 = pf.get()[0].get('PF01')
            pick = picks_db[(picks_db['DOC_TYPE'] == pf.PF01) & (picks_db['DOCNO'] == i['IMNUD06'][10:])].values
            #logging.info('-------------------------IMN pick----------------------------' + i['IMNUD06'][10:] + ' ' + pf.PF01)
            #logging.info(pick)
            for row in pick:
                data = dict(zip(picks_column, row))
                lotNo = data['date']   
                #lotNo += smf_db[smf_db['barcode_en'] == data['en']]['tt_facno'].values[0]
                if data['lotno'] >'' :
                    lotNo += data['lotno']
                elif data['USERIDS'] =='Y06' :
                    lotNo +='KYNN'
                elif data['USERIDS'] =='C06' :
                    lotNo +='BC'
                else :
                    lotNo += smf_db[smf_db['barcode_en'] == data['en']]['tt_facno'].values[0]
                data['lotNo'] = lotNo
                data['form_code'] = i['IMNUD06']
                datalist.append(data)
    
    return datalist
