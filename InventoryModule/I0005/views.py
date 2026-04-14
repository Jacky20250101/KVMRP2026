from django.shortcuts import render,HttpResponse
from django.http import JsonResponse
import json,threading,time,datetime
import numpy as np
import pandas as pd
import logging

from main.views import user_require
from model import KR_SMfactor,KV_PickCargo
from I0005 import model

# Create your views here.

programName = 'I0005'
log_filename = 'APIScan-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\python\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')
lock = threading.Lock()


# 網站入口
@user_require
def main(request):
    if request.method == 'GET':
        return render(request,'I0005/main.html')


def pickdata(request):
    if request.POST.get('en') == '':
        return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    smf = KR_SMfactor.SMfactor()
    smf.barcode_en = request.POST['en']
    en = smf.get_en()[0]['en']

    datalist = list()
    Pickgo = model.Pickgo(en,request.POST['date'])
    KV_Pick, columns = model.KV_Pickgo(smf.barcode_en)
    column = [row[0] for row in columns]
    KV_Pick_db = pd.DataFrame(np.array(KV_Pick), columns=column) if KV_Pick else pd.DataFrame()
    # 出庫後延遲3分鐘才能還原--s
    for row in Pickgo:
        try:
            data = KV_Pick_db[KV_Pick_db['IM_SANO1'] == row['OGA01']].values[0]
            if data[1] + datetime.timedelta(minutes=3) < datetime.datetime.now():
                datalist.append(row)
        except:
            # 當找不到資料時可以重複還原
            datalist.append(row)
    # 出庫後延遲3分鐘才能還原--e

    return JsonResponse(datalist, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')


def recovery(request):
    logging.info('57------------recovery--------------')
    if request.POST.get('pickdata') == '[]':
        time.sleep(1)
        return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    en = request.POST['en']
    
    pickdata = json.loads(request.POST['pickdata'])
    logging.info('64------------recovery--------------')
    for row in pickdata:
        model.KV_sagood_De(row['OGA01'])
        logging.info('66------------KV_sagood_De--------------')
        model.KV_sagooddetail_De(row['OGA01'])
        logging.info('69------------KV_sagooddetail_De--------------')
        model.KV_imsatemp_De(row['OGA01'])
        logging.info('71------------KV_imsatemp_De--------------')
        model.KV_imsatemp1_De(row['OGA01'])
        logging.info('73------------KV_imsatemp1_De--------------')
        model.UpdateIM_SANO1_Null(en,row['OGA01'])
        logging.info('75------------UpdateIM_SANO1_Null--------------')
        model.KR_itfile_d_Up(row['OGA01'])
        logging.info('77------------KR_itfile_d_Up--------------')
        model.KV_oga_file_Up(row['OGA01'])
        logging.info('79------------KV_oga_file_Up--------------')
        model.KV_imm_file_Up(row['OGA01'])
        logging.info('81------------KV_imm_file_Up--------------')
    time.sleep(1)  # 單一筆的時候處理太快了，會造成遠短螢幕鎖定失效
    return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')