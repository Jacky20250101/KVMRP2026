from django.shortcuts import render,redirect,HttpResponse
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import numpy as np
import pandas as pd
import json, threading, time, datetime
import logging
from main import base
from main.views import user_require
from KV0002 import model
from model import KV_SFB_FILE
#from model import KV_BMM_FILE
from model import KV_SFU_FILE,KV_IMA_FILE
from model import KV_SFV_FILE,KV_IMG_FILE,KV_IMGG_FILE,KV_SMC_FILE
from model import KV_SMD_FILE,KV_TLF_FILE,KV_SFH_FILE,BPMSysUsers
from KV0002.models import KV_BMM_FILE_DAO

# Create your views here.
log_filename = 'APIScan-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\pythontest\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')
                        
lock = threading.Lock()

#網站入口
@user_require
def main(request):
    if request.method == 'GET':
        return render(request,'KV0002/main.html')

#工單查詢
def Q_workOrder(request):
    if request.method == 'GET':
        return  redirect('KV0002:main')
    if request.POST.get('en') != '':
        query = {'barcode_en' : request.POST['en']}
        smf = base.Q_SMfactor(query)
        
        sfb = KV_SFB_FILE.SFB_FILE()
        sfb.SFB81 = request.POST['date']
        sfb.SFB82 = smf[0]['smf01']
        sfb.SFBPLANT = smf[0]['uc']
        logging.info(sfb.SFB81)
        logging.info(sfb.SFB82)
        logging.info(sfb.SFBPLANT)
        
        db_q = sfb.get2()
    else:
        db_q = ''
    return JsonResponse(db_q,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')

#入庫資料
def Q_BOM01(request):
    if request.method == "GET":
        return redirect('KV002:main')
    if request.POST.get('workOrderBom') != '':
        e1 = request.POST['en']
        query = {'barcode_en': request.POST['en']}
        smf = base.Q_SMfactor(query)
        date = request.POST['date'].replace("-","")[2:]
        sfb01 = request.POST['sfb01']
        group = date + smf[0]['tt_facno']

        CF = ""
        TF = ""
        logging.info('---------------Certification----------------------')
        
        Certification = json.loads(request.POST.get('Certification'))
        logging.info(Certification)
        for row in Certification:
            if row['name'][0] == 'C':
                CF = row['name'][0]
            elif row['name'][0] == 'T':
                TF = row['name'][0]
        

        bmm = KV_BMM_FILE_DAO.BMM_FILE_DAO(group=group,CF=CF,TF=TF)
        bmm.BMM01 = request.POST['workOrderBom']
        bmm.PLANT = smf[0]['uc']
        
        db_q = bmm.get_Bom(bmm.BMM01, sfb01,group)
        if request.POST['defdata'] == "true":#預代生產數量
            produce, columns = model.produce(request.POST['en'],request.POST['date'])
            if produce:
                column = [row[0] for row in columns]
                produce_db = pd.DataFrame(np.array(produce), columns=column)
                for row in db_q:
                    if CF=='C' and TF=='T' and (e1=='N' or e1 =='I'):
                        row["EN"]=row["EN"][:6]+'BCT'
                    elif CF=='C' and TF=='' and (e1=='N' or e1 =='I'):
                        row["EN"]=row["EN"][:6]+'BC'
                    elif CF=='' and TF=='T' and (e1=='N' or e1 =='I'):
                        row["EN"]=row["EN"][:6]+'BT'
                    data = produce_db[produce_db['PR_NO']== row['BMM03']]['PR_OKW'].values
                    row['AMOUNT'] = data[0] if data else 0
    else:
        db_q = ''
    return JsonResponse(db_q,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
    
    
def Q_BOM(request):
    if request.method == "GET":
        return redirect('KV002:main')
    if request.POST.get('sfb01') != '':
        logging.info('-----------------db_q----------')
        e1 = request.POST['en']
        sfb01 = request.POST['sfb01']
        query = {'barcode_en': request.POST['en']}
        bmm01 = request.POST['workOrderBom']
        smf = base.Q_SMfactor(query)
        date = request.POST['date'].replace("-","")[2:]
        group = date 

        CF = ""
        TF = ""
        logging.info('---------------Q_BOM----------------------')
        
        Certification = json.loads(request.POST.get('Certification'))
        logging.info(Certification)
        for row in Certification:
            if row['name'][0] == 'C':
                CF = row['name'][0]
            elif row['name'][0] == 'T':
                TF = row['name'][0]
        
        logging.info(bmm01) 
        logging.info(sfb01) 
        logging.info(group) 
        db_q = model.get_Bom(bmm01, sfb01,group)
        logging.info(db_q)
        if request.POST['defdata'] == "true":#預代生產數量
            produce, columns = model.produce(request.POST['en'],request.POST['date'])
            if produce:
                column = [row[0] for row in columns]
                produce_db = pd.DataFrame(np.array(produce), columns=column)
                for row in db_q:
                    data = produce_db[produce_db['PR_NO']== row['BMM03']]['PR_OKW'].values
                    row['AMOUNT'] = data[0] if data else 0
    else:
        db_q = ''
    return JsonResponse(db_q,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')

#產生入庫單
def I_sfu(request):
    if request.POST.get('data') != '[]':
        # threads = []
        # thread = threading.Thread(target=I_sfu_db,args=(request,))
        # thread.start()
        # threads.append(threading.Thread(target=I_sfu_db, args=(request,)))
        # threads[0].start()
        # threads[0].join()
        
        logging.info('----I_sfu----------')
        logging.info(request.POST['workOrder'])

        bpm = BPMSysUsers.BPMSysUsers()
        bpm.Account = request.user
        TTuser = bpm.get()
        if TTuser:
            TTuser = TTuser[0]
            user = TTuser['TT_prno'] if TTuser['TT_prno'] != '' and TTuser['TT_prno'] is not None else TTuser['Account']
            group = TTuser['HRother_dept'] if TTuser['HRother_dept'] != '' and TTuser['HRother_dept'] is not None else 'KV5300'
        else:
            user = 'tiptop'
            group = 'KV5300'

        smf = base.Q_SMfactor({'barcode_en': request.POST['en']})[0]  # 基本參數查詢
        PLANT = {'KV': 'V', 'KV1': 'C', 'KV2': 'Y'}
        SfTTiT = {'C10119': 'Y', 'C10021': 'C', 'C10023': 'Q'}

        if request.POST['workOrder']:
            sfb = KV_SFB_FILE.SFB_FILE()
            sfb.SFB01 = request.POST['workOrder']
            SFB_FILE = sfb.get()
            SFB_FILE = SFB_FILE[0]
            YY = SFB_FILE['SFB81'].strftime("%Y")[2:]
            MM = SFB_FILE['SFB81'].strftime("%m")
            #form = PLANT[SFB_FILE['SFBPLANT']] + "S080-" + YY + MM
            form = SfTTiT[SFB_FILE['SFBUD04']] + "S080-" + YY + MM
            SfTTiT
            sfu = KV_SFU_FILE.SFU_FILE()
            sfu.SFU01 = form
            # 入庫單頭流水編號--s
            maxSFU01 = sfu.get_maxSFU01()[0]['SFU01']
            nextcode = int(maxSFU01[10:] if maxSFU01 != None else '0')
            nextcode = "%04d" % (nextcode + 1)
            wtcode = form + nextcode
            # 入庫單頭流水編號--e

            # print(wtcode)
            # 入庫單頭資料產生---s
            sfu.SFU00 = '1'
            sfu.SFU01 = wtcode
            sfu.SFU02 = SFB_FILE['SFB13'].strftime("%Y-%m-%d")
            sfu.SFU04 = SFB_FILE['SFB82']
            # sfu.SFUPOST = 'Y'  # 過帳
            sfu.SFUPOST = 'N'
            sfu.SFUUSER = user
            sfu.SFUGRUP = group
            sfu.SFUMODU = sfu.SFUUSER
            sfu.SFUDATE = sfu.SFU02
            sfu.SFUCONF = 'Y'  # 確認
            sfu.SFU14 = sfu.SFU02
            sfu.SFUPLANT = SFB_FILE['SFBPLANT']
            sfu.SFULEGAL = 'KV'
            sfu.SFUORIU = sfu.SFUUSER
            sfu.SFUORIG = sfu.SFUGRUP
            sfu.SFU15 = '1'  # 狀態
            sfu.SFU16 = sfu.SFUUSER
            sfu.SFUMKSG = 'N'
            sfu.SFUUD02 = 'KV0002'
            sfu.SFUUD03 = 'Y'  # 設定TT lock
            sfu.creat()
            # 入庫單頭資料產生---e

            a = 0
            ima = KV_IMA_FILE.IMA_FILE()
            img = KV_IMG_FILE.IMG_FILE()
            # tlf = KV_TLF_FILE.TLF_FILE()
            # sfh = KV_SFH_FILE.SFH_FILE()
            imgg = KV_IMGG_FILE.IMGG_FILE()
            smc = KV_SMC_FILE.SMC_FILE()
            smd = KV_SMD_FILE.SMD_FILE()
            parameterSFV = []
            parameterIMG = []
            parameterIMGG = []
            logging.info('---------------I_SFU----------------------')
            logging.info(request.POST['data'])
            for row in json.loads(request.POST['data']):
                
                try:
                    if float(row['AMOUNT']) > 0:
                        logging.info('228')
                        logging.info(row['AMOUNT'])
                        paraImgDict = {}
                        paraImggDict = {}
                        ima.IMA01 = row['BMM03']
                        IMA_FILE = ima.get()
                        IMA_FILE = IMA_FILE[0]
                        # 產生單身資料---s
                        a += 1
                        sfv = KV_SFV_FILE.SFV_FILE()
                        sfv.SFV01 = wtcode
                        sfv.SFV03 = a
                        sfv.SFV11 = request.POST['workOrder']
                        sfv.SFV04 = row['BMM03']
                        sfv.SFV05 = IMA_FILE['IMA35'][0:3] + smf['smf02']
                        sfv.SFV06 = ' '
                        sfv.SFV07 = row['EN'].replace('<br>','')
                        sfv.SFV08 = IMA_FILE['IMA25']
                        sfv.SFV09 = float(row['AMOUNT'])
                        sfv.SFV16 = 'N' if SFB_FILE['SFB05'] == row['BMM03'] else 'Y'
                        sfv.SFV33 = '' if IMA_FILE['IMA906'] == '1' else IMA_FILE['IMA907']
                        sfv.SFV34 = 0
                        sfv.SFV35 = '' if IMA_FILE['IMA906'] == '1' else '0'
                        sfv.SFV30 = IMA_FILE['IMA25']
                        sfv.SFV32 = float(row['AMOUNT'])
                        sfv.SFVPLANT = SFB_FILE['SFBPLANT']
                        sfv.SFVLEGAL = 'KV'
                        # sfv.creat2()
                        # 產生單身資料---e

                        # 產生庫存資料---s
                        img.IMG01 = sfv.SFV04
                        img.IMG02 = sfv.SFV05
                        img.IMG03 = sfv.SFV06
                        img.IMG04 = sfv.SFV07
                        IMG_FILE = img.get()
                        
                        if not IMG_FILE:
                            img.IMG05 = sfv.SFV01
                            img.IMG06 = sfv.SFV03
                            img.IMG09 = sfv.SFV30
                            img.IMG10 = 0
                            img.IMG14 = sfu.SFUDATE
                            img.IMG15 = sfu.SFUDATE
                            img.IMG16 = sfu.SFUDATE
                            img.IMG17 = sfu.SFUDATE
                            img.IMG18 = sfu.SFU14
                            img.IMA71 = IMA_FILE['IMA71']
                            img.IMG37 = sfu.SFUDATE
                            img.IMGPLANT = sfv.SFVPLANT
                            img.IMGLEGAL = sfv.SFVLEGAL

                            paraImgDict['IMG01'] = img.IMG01
                            paraImgDict['IMG02'] = img.IMG02
                            paraImgDict['IMG03'] = img.IMG03
                            paraImgDict['IMG04'] = img.IMG04
                            paraImgDict['IMG05'] = img.IMG05
                            paraImgDict['IMG06'] = img.IMG06
                            paraImgDict['IMG09'] = img.IMG09
                            paraImgDict['IMG10'] = img.IMG10
                            paraImgDict['IMG11'] = img.IMG11
                            paraImgDict['IMG14'] = img.IMG14
                            paraImgDict['IMG15'] = img.IMG15
                            paraImgDict['IMG16'] = img.IMG16
                            paraImgDict['IMG17'] = img.IMG17
                            paraImgDict['IMG18'] = img.IMG18
                            paraImgDict['IMG20'] = img.IMG20
                            paraImgDict['IMG21'] = img.IMG21
                            paraImgDict['IMG22'] = img.IMG22
                            paraImgDict['IMG23'] = img.IMG23
                            paraImgDict['IMG24'] = img.IMG24
                            paraImgDict['IMG25'] = img.IMG25
                            paraImgDict['IMG27'] = img.IMG27
                            paraImgDict['IMG28'] = img.IMG28
                            paraImgDict['IMG30'] = img.IMG30
                            paraImgDict['IMG31'] = img.IMG31
                            paraImgDict['IMG31'] = img.IMG31
                            paraImgDict['IMG31'] = img.IMG31
                            paraImgDict['IMG32'] = img.IMG32
                            paraImgDict['IMG33'] = img.IMG33
                            paraImgDict['IMG34'] = img.IMG34
                            paraImgDict['IMG37'] = img.IMG37
                            paraImgDict['IMGPLANT'] = img.IMGPLANT
                            paraImgDict['IMGLEGAL'] = img.IMGLEGAL
                            paraImgDict['IMA71'] = img.IMA71

                            # img.creat2(parameterIMG)
                            # IMG_FILE = img.get()
                        """IMG_FILE = IMG_FILE[0]
                        img.IMG10 = sfv.SFV32
                        img.updata()

                        tlf.TLF01 = sfv.SFV04
                        tlf.TLF024 = sfv.SFV32 + IMG_FILE['IMG10']
                        tlf.TLF025 = sfv.SFV30
                        tlf.TLF026 = sfv.SFV11
                        tlf.TLF027 = sfv.SFV03
                        tlf.TLF030 = sfv.SFVPLANT
                        tlf.TLF031 = sfv.SFV05
                        tlf.TLF033 = sfv.SFV07
                        tlf.TLF034 = tlf.TLF024
                        tlf.TLF035 = sfv.SFV30
                        tlf.TLF036 = sfv.SFV01
                        tlf.TLF037 = sfv.SFV03
                        tlf.TLF06 = sfu.SFU14
                        tlf.TLF09 = sfu.SFUUSER
                        tlf.TLF10 = sfv.SFV32
                        tlf.TLF11 = sfv.SFV30
                        tlf.TLF18 = img.sumIMG10()
                        tlf.TLF19 = sfu.SFU04
                        tlf.TLF62 = sfv.SFV11
                        tlf.TLF902 = sfv.SFV05
                        tlf.TLF904 = sfv.SFV07
                        tlf.TLF905 = sfv.SFV01
                        tlf.TLF906 = sfv.SFV03
                        tlf.TLFPLANT = sfv.SFVPLANT
                        tlf.creat()

                        sfh.SFH01 = sfv.SFV11
                        sfh.SFH02 = sfu.SFU14
                        sfh.SFH04 = sfv.SFV04
                        sfh.SFH06 = sfv.SFV32
                        sfh.SFH07 = sfv.SFV30
                        sfh.SFH08 = sfv.SFV05
                        sfh.SFH10 = sfv.SFV07
                        sfh.SFH13 = sfv.SFV01
                        sfh.SFH14 = sfv.SFV03
                        sfh.SFHPLANT = sfv.SFVPLANT
                        sfh.creat()"""

                        if str(IMA_FILE['IMA906']) == '3':
                            imgg.IMGG01 = sfv.SFV04
                            imgg.IMGG02 = sfv.SFV05
                            imgg.IMGG03 = sfv.SFV06
                            imgg.IMGG04 = sfv.SFV07
                            imgg.IMGG09 = IMA_FILE['IMA907']
                            IMGG_FILE = imgg.get()
                            if not IMGG_FILE:
                                smc.SMC01 = IMA_FILE['IMA907']
                                smc.SMC02 = IMA_FILE['IMA25']
                                SMC_FILE = smc.get()
                                if SMC_FILE:
                                    SMC_FILE = SMC_FILE[0]
                                    imgg.IMGG20 = SMC_FILE['SMC03']
                                    imgg.IMGG21 = SMC_FILE['SMC04']
                                    imgg.IMGG211 = SMC_FILE['SMC04']
                                else:
                                    smd.SMD01 = sfv.SFV04
                                    smd.SMD03 = sfv.SFV30
                                    SMD_FILE = smd.get()
                                    SMD_FILE = SMD_FILE[0]
                                    imgg.IMGG20 = SMD_FILE['SMD06']
                                    imgg.IMGG21 = SMD_FILE['SMD06']
                                    imgg.IMGG211 = SMD_FILE['SMD06']
                                imgg.IMGG00 = '2'
                                imgg.IMGG01 = sfv.SFV04
                                imgg.IMGG02 = sfv.SFV05
                                imgg.IMGG03 = sfv.SFV06
                                imgg.IMGG04 = sfv.SFV07
                                imgg.IMGG05 = sfv.SFV01
                                imgg.IMGG06 = sfv.SFV03
                                imgg.IMGG09 = IMA_FILE['IMA907']
                                imgg.IMGG10 = 0
                                imgg.IMGG15 = sfu.SFUDATE
                                imgg.IMGG16 = sfu.SFUDATE
                                imgg.IMGG17 = sfu.SFUDATE
                                imgg.IMGG18 = sfu.SFU14
                                imgg.IMA71 = IMA_FILE['IMA71']
                                imgg.IMGGPLANT = sfv.SFVPLANT
                                imgg.IMGGLEGAL = sfv.SFVLEGAL

                                paraImggDict['IMGG00'] = imgg.IMGG00
                                paraImggDict['IMGG01'] = imgg.IMGG01
                                paraImggDict['IMGG02'] = imgg.IMGG02
                                paraImggDict['IMGG03'] = imgg.IMGG03
                                paraImggDict['IMGG04'] = imgg.IMGG04
                                paraImggDict['IMGG05'] = imgg.IMGG05
                                paraImggDict['IMGG06'] = imgg.IMGG06
                                paraImggDict['IMGG09'] = imgg.IMGG09
                                paraImggDict['IMGG10'] = imgg.IMGG10
                                paraImggDict['IMGG15'] = imgg.IMGG15
                                paraImggDict['IMGG16'] = imgg.IMGG16
                                paraImggDict['IMGG17'] = imgg.IMGG17
                                paraImggDict['IMGG18'] = imgg.IMGG18
                                paraImggDict['IMGG20'] = imgg.IMGG20
                                paraImggDict['IMGG21'] = imgg.IMGG21
                                paraImggDict['IMGG211'] = imgg.IMGG211
                                paraImggDict['IMGGPLANT'] = imgg.IMGGPLANT
                                paraImggDict['IMGGLEGAL'] = imgg.IMGGLEGAL
                                paraImggDict['IMA71'] = imgg.IMA71
                                # imgg.creat2()
                            if int(sfv.SFV35) > 0:
                                # 以後有用到參考數量在寫入
                                pass
                        if paraImgDict:
                            parameterIMG.append(paraImgDict)
                        if paraImggDict:
                            parameterIMGG.append(paraImggDict)
                        parameterSFV.append(sfv.__dict__)
                        # 產生庫存資料---e
                except Exception as ex:
                    logging.info(ex)
                    pass
            logging.info('431----parameterSFV')
            logging.info(parameterSFV)
            logging.info(parameterIMG)
            logging.info(parameterIMGG)
            KV_SFV_FILE.SFV_FILE().creat2(parameterSFV)
            KV_IMG_FILE.IMG_FILE().creat2(parameterIMG)
            KV_IMGG_FILE.IMGG_FILE().creat2(parameterIMGG)

            """sfh06 = sfh.sumSFH06()[0] if sfh.sumSFH06()[0]['SFH06'] != None else {'SFH06': 0}
            sfb.SFB09 = sfh06['SFH06']
            sfb.SFB04 = '7'
            sfb.updataSFB09()"""

            sfu.SFUUD03 = 'N'  # 設定TT unlock
            sfu.unlock()
    resp_data = {"wtcode": wtcode,"status":"200"}
    return JsonResponse(resp_data, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

@csrf_exempt
def ISFU(request):
    logging.info('---------------request----------------------')
    
    #logging.info(request.body)
    if request.body != '':
        # threads = []
        # thread = threading.Thread(target=I_sfu_db,args=(request,))
        # thread.start()
        # threads.append(threading.Thread(target=I_sfu_db, args=(request,)))
        # threads[0].start()
        # threads[0].join()
        obj = json.loads(request.body)
        logging.info('---------------obj----------------------')
        logging.info(obj['workOrder'])
        
        #obj['en']
        for row1 in obj['data'] :
            if (float(row1['AMOUNT'])>0):
                logging.info(row1)
        return HttpResponse(1)
        
        bpm = BPMSysUsers.BPMSysUsers()
        bpm.Account = request.user
        TTuser = bpm.get()
        if TTuser:
            TTuser = TTuser[0]
            user = TTuser['TT_prno'] if TTuser['TT_prno'] != '' and TTuser['TT_prno'] is not None else TTuser['Account']
            group = TTuser['HRother_dept'] if TTuser['HRother_dept'] != '' and TTuser['HRother_dept'] is not None else 'KV5300'
        else:
            user = 'tiptop'
            group = 'KV5300'

        #smf = base.Q_SMfactor({'barcode_en': request.POST['en']})[0]  # 基本參數查詢
        smf = base.Q_SMfactor({'barcode_en': obj['en']})[0]  # 基本參數查詢
        PLANT = {'KV': 'V', 'KV1': 'C', 'KV2': 'Y'}
            
        #if request.POST['workOrder']:
        if obj['workOrder']:
            workNO = obj['workOrder']
            sfb = KV_SFB_FILE.SFB_FILE()
            sfb.SFB01 = obj['workOrder']
            SFB_FILE = sfb.get()
            SFB_FILE = SFB_FILE[0]
            YY = SFB_FILE['SFB81'].strftime("%Y")[2:]
            MM = SFB_FILE['SFB81'].strftime("%m")
            form = PLANT[SFB_FILE['SFBPLANT']] + "S080-" + YY + MM
            sfu = KV_SFU_FILE.SFU_FILE()
            sfu.SFU01 = form
            # 入庫單頭流水編號--s
            maxSFU01 = sfu.get_maxSFU01()[0]['SFU01']
            nextcode = int(maxSFU01[10:] if maxSFU01 != None else '0')
            nextcode = "%04d" % (nextcode + 1)
            wtcode = form + nextcode
            # 入庫單頭流水編號--e

            # print(wtcode)
            # 入庫單頭資料產生---s
            sfu.SFU00 = '1'
            sfu.SFU01 = wtcode
            sfu.SFU02 = SFB_FILE['SFB13'].strftime("%Y-%m-%d")
            sfu.SFU04 = SFB_FILE['SFB82']
            # sfu.SFUPOST = 'Y'  # 過帳
            sfu.SFUPOST = 'N'
            sfu.SFUUSER = user
            sfu.SFUGRUP = group
            sfu.SFUMODU = sfu.SFUUSER
            sfu.SFUDATE = sfu.SFU02
            sfu.SFUCONF = 'Y'  # 確認
            sfu.SFU14 = sfu.SFU02
            sfu.SFUPLANT = SFB_FILE['SFBPLANT']
            sfu.SFULEGAL = 'KV'
            sfu.SFUORIU = sfu.SFUUSER
            sfu.SFUORIG = sfu.SFUGRUP
            sfu.SFU15 = '1'  # 狀態
            sfu.SFU16 = sfu.SFUUSER
            sfu.SFUMKSG = 'N'
            sfu.SFUUD02 = 'KV0002'
            sfu.SFUUD03 = 'Y'  # 設定TT lock
            sfu.creat()
            # 入庫單頭資料產生---e

            a = 0
            ima = KV_IMA_FILE.IMA_FILE()
            img = KV_IMG_FILE.IMG_FILE()
            # tlf = KV_TLF_FILE.TLF_FILE()
            # sfh = KV_SFH_FILE.SFH_FILE()
            imgg = KV_IMGG_FILE.IMGG_FILE()
            smc = KV_SMC_FILE.SMC_FILE()
            smd = KV_SMD_FILE.SMD_FILE()
            parameterSFV = []
            parameterIMG = []
            parameterIMGG = []
            
            #for row in json.loads(request.POST['data']):
            for row in obj:
                try:
                    if float(row['AMOUNT']) > 0:
                        paraImgDict = {}
                        paraImggDict = {}
                        ima.IMA01 = row['BMM03']
                        IMA_FILE = ima.get()
                        IMA_FILE = IMA_FILE[0]
                        # 產生單身資料---s
                        a += 1
                        sfv = KV_SFV_FILE.SFV_FILE()
                        sfv.SFV01 = wtcode
                        sfv.SFV03 = a
                        sfv.SFV11 = workNO
                        sfv.SFV04 = row['BMM03']
                        sfv.SFV05 = IMA_FILE['IMA35'][0:3] + smf['smf02']
                        sfv.SFV06 = ' '
                        sfv.SFV07 = row['EN']
                        sfv.SFV08 = IMA_FILE['IMA25']
                        sfv.SFV09 = float(row['AMOUNT'])
                        sfv.SFV16 = 'N' if SFB_FILE['SFB05'] == row['BMM03'] else 'Y'
                        sfv.SFV33 = '' if IMA_FILE['IMA906'] == '1' else IMA_FILE['IMA907']
                        sfv.SFV34 = 0
                        sfv.SFV35 = '' if IMA_FILE['IMA906'] == '1' else '0'
                        sfv.SFV30 = IMA_FILE['IMA25']
                        sfv.SFV32 = float(row['AMOUNT'])
                        sfv.SFVPLANT = SFB_FILE['SFBPLANT']
                        sfv.SFVLEGAL = 'KV'
                        # sfv.creat2()
                        # 產生單身資料---e

                        # 產生庫存資料---s
                        img.IMG01 = sfv.SFV04
                        img.IMG02 = sfv.SFV05
                        img.IMG03 = sfv.SFV06
                        img.IMG04 = sfv.SFV07
                        IMG_FILE = img.get()
                        if not IMG_FILE:
                            img.IMG05 = sfv.SFV01
                            img.IMG06 = sfv.SFV03
                            img.IMG09 = sfv.SFV30
                            img.IMG10 = 0
                            img.IMG14 = sfu.SFUDATE
                            img.IMG15 = sfu.SFUDATE
                            img.IMG16 = sfu.SFUDATE
                            img.IMG17 = sfu.SFUDATE
                            img.IMG18 = sfu.SFU14
                            img.IMA71 = IMA_FILE['IMA71']
                            img.IMG37 = sfu.SFUDATE
                            img.IMGPLANT = sfv.SFVPLANT
                            img.IMGLEGAL = sfv.SFVLEGAL

                            paraImgDict['IMG01'] = img.IMG01
                            paraImgDict['IMG02'] = img.IMG02
                            paraImgDict['IMG03'] = img.IMG03
                            paraImgDict['IMG04'] = img.IMG04
                            paraImgDict['IMG05'] = img.IMG05
                            paraImgDict['IMG06'] = img.IMG06
                            paraImgDict['IMG09'] = img.IMG09
                            paraImgDict['IMG10'] = img.IMG10
                            paraImgDict['IMG11'] = img.IMG11
                            paraImgDict['IMG14'] = img.IMG14
                            paraImgDict['IMG15'] = img.IMG15
                            paraImgDict['IMG16'] = img.IMG16
                            paraImgDict['IMG17'] = img.IMG17
                            paraImgDict['IMG18'] = img.IMG18
                            paraImgDict['IMG20'] = img.IMG20
                            paraImgDict['IMG21'] = img.IMG21
                            paraImgDict['IMG22'] = img.IMG22
                            paraImgDict['IMG23'] = img.IMG23
                            paraImgDict['IMG24'] = img.IMG24
                            paraImgDict['IMG25'] = img.IMG25
                            paraImgDict['IMG27'] = img.IMG27
                            paraImgDict['IMG28'] = img.IMG28
                            paraImgDict['IMG30'] = img.IMG30
                            paraImgDict['IMG31'] = img.IMG31
                            paraImgDict['IMG31'] = img.IMG31
                            paraImgDict['IMG31'] = img.IMG31
                            paraImgDict['IMG32'] = img.IMG32
                            paraImgDict['IMG33'] = img.IMG33
                            paraImgDict['IMG34'] = img.IMG34
                            paraImgDict['IMG37'] = img.IMG37
                            paraImgDict['IMGPLANT'] = img.IMGPLANT
                            paraImgDict['IMGLEGAL'] = img.IMGLEGAL
                            paraImgDict['IMA71'] = img.IMA71

                            # img.creat2(parameterIMG)
                            # IMG_FILE = img.get()
                        """IMG_FILE = IMG_FILE[0]
                        img.IMG10 = sfv.SFV32
                        img.updata()

                        tlf.TLF01 = sfv.SFV04
                        tlf.TLF024 = sfv.SFV32 + IMG_FILE['IMG10']
                        tlf.TLF025 = sfv.SFV30
                        tlf.TLF026 = sfv.SFV11
                        tlf.TLF027 = sfv.SFV03
                        tlf.TLF030 = sfv.SFVPLANT
                        tlf.TLF031 = sfv.SFV05
                        tlf.TLF033 = sfv.SFV07
                        tlf.TLF034 = tlf.TLF024
                        tlf.TLF035 = sfv.SFV30
                        tlf.TLF036 = sfv.SFV01
                        tlf.TLF037 = sfv.SFV03
                        tlf.TLF06 = sfu.SFU14
                        tlf.TLF09 = sfu.SFUUSER
                        tlf.TLF10 = sfv.SFV32
                        tlf.TLF11 = sfv.SFV30
                        tlf.TLF18 = img.sumIMG10()
                        tlf.TLF19 = sfu.SFU04
                        tlf.TLF62 = sfv.SFV11
                        tlf.TLF902 = sfv.SFV05
                        tlf.TLF904 = sfv.SFV07
                        tlf.TLF905 = sfv.SFV01
                        tlf.TLF906 = sfv.SFV03
                        tlf.TLFPLANT = sfv.SFVPLANT
                        tlf.creat()

                        sfh.SFH01 = sfv.SFV11
                        sfh.SFH02 = sfu.SFU14
                        sfh.SFH04 = sfv.SFV04
                        sfh.SFH06 = sfv.SFV32
                        sfh.SFH07 = sfv.SFV30
                        sfh.SFH08 = sfv.SFV05
                        sfh.SFH10 = sfv.SFV07
                        sfh.SFH13 = sfv.SFV01
                        sfh.SFH14 = sfv.SFV03
                        sfh.SFHPLANT = sfv.SFVPLANT
                        sfh.creat()"""

                        if str(IMA_FILE['IMA906']) == '3':
                            imgg.IMGG01 = sfv.SFV04
                            imgg.IMGG02 = sfv.SFV05
                            imgg.IMGG03 = sfv.SFV06
                            imgg.IMGG04 = sfv.SFV07
                            imgg.IMGG09 = IMA_FILE['IMA907']
                            IMGG_FILE = imgg.get()
                            if not IMGG_FILE:
                                smc.SMC01 = IMA_FILE['IMA907']
                                smc.SMC02 = IMA_FILE['IMA25']
                                SMC_FILE = smc.get()
                                if SMC_FILE:
                                    SMC_FILE = SMC_FILE[0]
                                    imgg.IMGG20 = SMC_FILE['SMC03']
                                    imgg.IMGG21 = SMC_FILE['SMC04']
                                    imgg.IMGG211 = SMC_FILE['SMC04']
                                else:
                                    smd.SMD01 = sfv.SFV04
                                    smd.SMD03 = sfv.SFV30
                                    SMD_FILE = smd.get()
                                    SMD_FILE = SMD_FILE[0]
                                    imgg.IMGG20 = SMD_FILE['SMD06']
                                    imgg.IMGG21 = SMD_FILE['SMD06']
                                    imgg.IMGG211 = SMD_FILE['SMD06']
                                imgg.IMGG00 = '2'
                                imgg.IMGG01 = sfv.SFV04
                                imgg.IMGG02 = sfv.SFV05
                                imgg.IMGG03 = sfv.SFV06
                                imgg.IMGG04 = sfv.SFV07
                                imgg.IMGG05 = sfv.SFV01
                                imgg.IMGG06 = sfv.SFV03
                                imgg.IMGG09 = IMA_FILE['IMA907']
                                imgg.IMGG10 = 0
                                imgg.IMGG15 = sfu.SFUDATE
                                imgg.IMGG16 = sfu.SFUDATE
                                imgg.IMGG17 = sfu.SFUDATE
                                imgg.IMGG18 = sfu.SFU14
                                imgg.IMA71 = IMA_FILE['IMA71']
                                imgg.IMGGPLANT = sfv.SFVPLANT
                                imgg.IMGGLEGAL = sfv.SFVLEGAL

                                paraImggDict['IMGG00'] = imgg.IMGG00
                                paraImggDict['IMGG01'] = imgg.IMGG01
                                paraImggDict['IMGG02'] = imgg.IMGG02
                                paraImggDict['IMGG03'] = imgg.IMGG03
                                paraImggDict['IMGG04'] = imgg.IMGG04
                                paraImggDict['IMGG05'] = imgg.IMGG05
                                paraImggDict['IMGG06'] = imgg.IMGG06
                                paraImggDict['IMGG09'] = imgg.IMGG09
                                paraImggDict['IMGG10'] = imgg.IMGG10
                                paraImggDict['IMGG15'] = imgg.IMGG15
                                paraImggDict['IMGG16'] = imgg.IMGG16
                                paraImggDict['IMGG17'] = imgg.IMGG17
                                paraImggDict['IMGG18'] = imgg.IMGG18
                                paraImggDict['IMGG20'] = imgg.IMGG20
                                paraImggDict['IMGG21'] = imgg.IMGG21
                                paraImggDict['IMGG211'] = imgg.IMGG211
                                paraImggDict['IMGGPLANT'] = imgg.IMGGPLANT
                                paraImggDict['IMGGLEGAL'] = imgg.IMGGLEGAL
                                paraImggDict['IMA71'] = imgg.IMA71
                                # imgg.creat2()
                            if int(sfv.SFV35) > 0:
                                # 以後有用到參考數量在寫入
                                pass
                        if paraImgDict:
                            parameterIMG.append(paraImgDict)
                        if paraImggDict:
                            parameterIMGG.append(paraImggDict)
                        parameterSFV.append(sfv.__dict__)
                        # 產生庫存資料---e
                except ValueError:
                    pass
            KV_SFV_FILE.SFV_FILE().creat2(parameterSFV)
            KV_IMG_FILE.IMG_FILE().creat2(parameterIMG)
            KV_IMGG_FILE.IMGG_FILE().creat2(parameterIMGG)

            """sfh06 = sfh.sumSFH06()[0] if sfh.sumSFH06()[0]['SFH06'] != None else {'SFH06': 0}
            sfb.SFB09 = sfh06['SFH06']
            sfb.SFB04 = '7'
            sfb.updataSFB09()"""

            sfu.SFUUD03 = 'N'  # 設定TT unlock
            sfu.unlock()
    return HttpResponse(1)
    

def I_sfu_db(request):
    # lock.acquire()
    bpm = BPMSysUsers.BPMSysUsers()
    bpm.Account = request.user
    TTuser = bpm.get()
    if TTuser :
        TTuser = TTuser[0]
        user = TTuser['TT_prno'] if TTuser['TT_prno'] != '' and TTuser['TT_prno'] != None else TTuser['Account']
        group = TTuser['HRother_dept'] if TTuser['HRother_dept'] != '' and TTuser['HRother_dept'] != None else 'KV5300'
    else:
        user = 'tiptop'
        group = 'KV5300'

    smf = base.Q_SMfactor({'barcode_en': request.POST['en']})[0]  # 基本參數查詢
    PLANT = {'KV': 'V', 'KV1': 'C', 'KV2': 'Y'}

    if request.POST['workOrder']:
        sfb = KV_SFB_FILE.SFB_FILE()
        sfb.SFB01 = request.POST['workOrder']
        SFB_FILE = sfb.get()
        SFB_FILE = SFB_FILE[0]
        YY = SFB_FILE['SFB81'].strftime("%Y")[2:]
        MM = SFB_FILE['SFB81'].strftime("%m")
        form = PLANT[SFB_FILE['SFBPLANT']] + "S080-" + YY + MM
        sfu = KV_SFU_FILE.SFU_FILE()
        sfu.SFU01 = form
        # 入庫單頭流水編號--s
        maxSFU01 = sfu.get_maxSFU01()[0]['SFU01']
        nextcode = int(maxSFU01[10:] if maxSFU01 != None else '0')
        nextcode = "%04d" % (nextcode + 1)
        wtcode = form + nextcode
        # 入庫單頭流水編號--e

        # print(wtcode)
        # 入庫單頭資料產生---s
        sfu.SFU00 = '1'
        sfu.SFU01 = wtcode
        sfu.SFU02 = SFB_FILE['SFB81'].strftime("%Y-%m-%d")
        sfu.SFU04 = SFB_FILE['SFB82']
        # sfu.SFUPOST = 'Y'  # 過帳
        sfu.SFUPOST = 'N'
        sfu.SFUUSER = user
        sfu.SFUGRUP = group
        sfu.SFUMODU = sfu.SFUUSER
        sfu.SFUDATE = sfu.SFU02
        sfu.SFUCONF = 'Y'  # 確認
        sfu.SFU14 = sfu.SFU02
        sfu.SFUPLANT = SFB_FILE['SFBPLANT']
        sfu.SFULEGAL = 'KV'
        sfu.SFUORIU = sfu.SFUUSER
        sfu.SFUORIG = sfu.SFUGRUP
        sfu.SFU15 = '1'  # 狀態
        sfu.SFU16 = sfu.SFUUSER
        sfu.SFUMKSG = 'N'
        sfu.SFUUD02 = 'KV0002'
        sfu.SFUUD03 = 'Y'# 設定TT lock
        sfu.creat()
        # 入庫單頭資料產生---e

        a = 0
        ima = KV_IMA_FILE.IMA_FILE()
        img = KV_IMG_FILE.IMG_FILE()
        tlf = KV_TLF_FILE.TLF_FILE()
        sfh = KV_SFH_FILE.SFH_FILE()
        imgg = KV_IMGG_FILE.IMGG_FILE()
        smc = KV_SMC_FILE.SMC_FILE()
        smd = KV_SMD_FILE.SMD_FILE()
        for row in json.loads(request.POST['data']):
            try:
                if float(row['AMOUNT']) > 0:
                    ima.IMA01 = row['BMM03']
                    IMA_FILE = ima.get()
                    IMA_FILE = IMA_FILE[0]
                    # 產生單身資料---s
                    a += 1
                    sfv = KV_SFV_FILE.SFV_FILE()
                    sfv.SFV01 = wtcode
                    sfv.SFV03 = a
                    sfv.SFV11 = request.POST['workOrder']
                    sfv.SFV04 = row['BMM03']
                    sfv.SFV05 = IMA_FILE['IMA35'][0:3] + smf['smf02']
                    sfv.SFV06 = ' '
                    sfv.SFV07 = row['EN']
                    sfv.SFV08 = IMA_FILE['IMA25']
                    sfv.SFV09 = float(row['AMOUNT'])
                    sfv.SFV16 = 'N' if SFB_FILE['SFB05'] == row['BMM03'] else 'Y'
                    sfv.SFV33 = '' if IMA_FILE['IMA906'] == '1' else IMA_FILE['IMA907']
                    sfv.SFV34 = 0
                    sfv.SFV35 = '' if IMA_FILE['IMA906'] == '1' else '0'
                    sfv.SFV30 = IMA_FILE['IMA25']
                    sfv.SFV32 = float(row['AMOUNT'])
                    sfv.SFVPLANT = SFB_FILE['SFBPLANT']
                    sfv.SFVLEGAL = 'KV'
                    sfv.creat()
                    # 產生單身資料---e

                    # 產生庫存資料---s
                    img.IMG01 = sfv.SFV04
                    img.IMG02 = sfv.SFV05
                    img.IMG03 = sfv.SFV06
                    img.IMG04 = sfv.SFV07
                    IMG_FILE = img.get()
                    if not IMG_FILE:
                        img.IMG05 = sfv.SFV01
                        img.IMG06 = sfv.SFV03
                        img.IMG09 = sfv.SFV30
                        img.IMG10 = 0
                        img.IMG14 = sfu.SFUDATE
                        img.IMG15 = sfu.SFUDATE
                        img.IMG16 = sfu.SFUDATE
                        img.IMG17 = sfu.SFUDATE
                        img.IMG18 = sfu.SFU14
                        img.IMA71 = IMA_FILE['IMA71']
                        img.IMG37 = sfu.SFUDATE
                        img.IMGPLANT = sfv.SFVPLANT
                        img.IMGLEGAL = sfv.SFVLEGAL
                        img.creat()
                        IMG_FILE = img.get()
                    """IMG_FILE = IMG_FILE[0]
                    img.IMG10 = sfv.SFV32
                    img.updata()

                    tlf.TLF01 = sfv.SFV04
                    tlf.TLF024 = sfv.SFV32 + IMG_FILE['IMG10']
                    tlf.TLF025 = sfv.SFV30
                    tlf.TLF026 = sfv.SFV11
                    tlf.TLF027 = sfv.SFV03
                    tlf.TLF030 = sfv.SFVPLANT
                    tlf.TLF031 = sfv.SFV05
                    tlf.TLF033 = sfv.SFV07
                    tlf.TLF034 = tlf.TLF024
                    tlf.TLF035 = sfv.SFV30
                    tlf.TLF036 = sfv.SFV01
                    tlf.TLF037 = sfv.SFV03
                    tlf.TLF06 = sfu.SFU14
                    tlf.TLF09 = sfu.SFUUSER
                    tlf.TLF10 = sfv.SFV32
                    tlf.TLF11 = sfv.SFV30
                    tlf.TLF18 = img.sumIMG10()
                    tlf.TLF19 = sfu.SFU04
                    tlf.TLF62 = sfv.SFV11
                    tlf.TLF902 = sfv.SFV05
                    tlf.TLF904 = sfv.SFV07
                    tlf.TLF905 = sfv.SFV01
                    tlf.TLF906 = sfv.SFV03
                    tlf.TLFPLANT = sfv.SFVPLANT
                    tlf.creat()

                    sfh.SFH01 = sfv.SFV11
                    sfh.SFH02 = sfu.SFU14
                    sfh.SFH04 = sfv.SFV04
                    sfh.SFH06 = sfv.SFV32
                    sfh.SFH07 = sfv.SFV30
                    sfh.SFH08 = sfv.SFV05
                    sfh.SFH10 = sfv.SFV07
                    sfh.SFH13 = sfv.SFV01
                    sfh.SFH14 = sfv.SFV03
                    sfh.SFHPLANT = sfv.SFVPLANT
                    sfh.creat()"""

                    if str(IMA_FILE['IMA906']) == '3':
                        imgg.IMGG01 = sfv.SFV04
                        imgg.IMGG02 = sfv.SFV05
                        imgg.IMGG03 = sfv.SFV06
                        imgg.IMGG04 = sfv.SFV07
                        imgg.IMGG09 = IMA_FILE['IMA907']
                        IMGG_FILE = imgg.get()
                        if not IMGG_FILE:
                            smc.SMC01 = IMA_FILE['IMA907']
                            smc.SMC02 = IMA_FILE['IMA25']
                            SMC_FILE = smc.get()
                            if SMC_FILE:
                                SMC_FILE = SMC_FILE[0]
                                imgg.IMGG20 = SMC_FILE['SMC03']
                                imgg.IMGG21 = SMC_FILE['SMC04']
                                imgg.IMGG211 = SMC_FILE['SMC04']
                            else:
                                smd.SMD01 = sfv.SFV04
                                smd.SMD03 = sfv.SFV30
                                SMD_FILE = smd.get()
                                SMD_FILE = SMD_FILE[0]
                                imgg.IMGG20 = SMD_FILE['SMD06']
                                imgg.IMGG21 = SMD_FILE['SMD06']
                                imgg.IMGG211 = SMD_FILE['SMD06']
                            imgg.IMGG00 = '2'
                            imgg.IMGG01 = sfv.SFV04
                            imgg.IMGG02 = sfv.SFV05
                            imgg.IMGG03 = sfv.SFV06
                            imgg.IMGG04 = sfv.SFV07
                            imgg.IMGG05 = sfv.SFV01
                            imgg.IMGG06 = sfv.SFV03
                            imgg.IMGG09 = IMA_FILE['IMA907']
                            imgg.IMGG10 = 0
                            imgg.IMGG15 = sfu.SFUDATE
                            imgg.IMGG16 = sfu.SFUDATE
                            imgg.IMGG17 = sfu.SFUDATE
                            imgg.IMGG18 = sfu.SFU14
                            imgg.IMA71 = IMA_FILE['IMA71']
                            imgg.IMGGPLANT = sfv.SFVPLANT
                            imgg.IMGGLEGAL = sfv.SFVLEGAL
                            imgg.creat()
                        if int(sfv.SFV35) > 0:
                            # 以後有用到參考數量在寫入
                            pass
                    # 產生庫存資料---e
            except ValueError:
                pass

        """sfh06 = sfh.sumSFH06()[0] if sfh.sumSFH06()[0]['SFH06'] != None else {'SFH06': 0}
        sfb.SFB09 = sfh06['SFH06']
        sfb.SFB04 = '7'
        sfb.updataSFB09()"""

        sfu.SFUUD03 = 'N'  # 設定TT unlock
        sfu.unlock()
    # lock.acquire()