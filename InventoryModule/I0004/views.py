from django.shortcuts import render,HttpResponse
from django.http import JsonResponse
import json,threading,time, datetime
import logging
from main.views import user_require
from model import KR_SMfactor,KR_SMbarcode01
from model import KV_PickCargo,KR_ITFILE_D,KR_ITFILE_M
from model import KR_PickForm,KR_TaskLog

# Create your views here.
programName = 'I0004'

log_filename = 'S0014-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\Test\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')

#網站入口
@user_require
def main(request):
    if request.method == 'GET':
        return render(request,'I0004/main.html')

def producsel(request):

    smb = KR_SMbarcode01.SMbarcode()
    smb.beh_no = request.POST.get('en')
    dict_q = smb.barcodnPick()
    return JsonResponse(dict_q,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')

def pickdata(request):
    if request.POST.get('en') == '':
        return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    smf = KR_SMfactor.SMfactor()
    smf.barcode_en = request.POST.get('en')
    en = smf.get_en()[0]['en']
    pc = KV_PickCargo.PickCargo()
    pc.oga41 = en
    pc.oga69 = request.POST.get('date')
    logging.info('------------pickdata------------')
    logging.info(en)
    
    if request.POST.get('en')=='I' or request.POST.get('en')=='N':
        dict_q = pc.getNI()
    else:
        dict_q = pc.get()
        #Oga01,to_char(Oga02,'yyyy-mm-dd') OGA02,Oga04,occ02
    #if request.POST.get('en')=="D":
    #    dict_q.append({"OGA01":"YM040-24110267","OGA02":"2024-11-28","OGA04":"C10119","OCC02":"金豐盛永康二廠"})
        
    return JsonResponse(dict_q,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')

def pickAdd(request):
    if request.POST.get('pickform') == '[]':
        return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    smf = KR_SMfactor.SMfactor()
    smf.barcode_en = request.POST.get('en')
    beh = request.POST.get('en')
    if beh == 'I' :
        beh ='N'
        
    en = smf.get_en()[0]['en']
    #logging.info('------------pickAdd------------')
    #logging.info(beh)
    #return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    
    log = KR_TaskLog.TaskLog()
    log.TL01 = programName
    log.TL04 = request.user
    log.creatLog()

    itfm = KR_ITFILE_M.ITFILE_M()
    itfd = KR_ITFILE_D.ITFILE_D()
    pickform = json.loads(request.POST.get('pickform'))[0]

    pf = KR_PickForm.PickForm()
    pf.PF02 = pickform.get('OGA01')[0:5]
    pf.PF01 = pf.get()[0].get('PF01')

    itfd.DOC_TYPE = pf.PF01
    itfd.DOCNO = pickform.get('OGA01')[10:]
    itfd.FUNC = "A"
    itfd.NDATE = time.strftime("%Y/%m/%d", time.localtime())
    itfd.CR_USERNO = en
    itfd.ITF01 = log.TL02
    itfd.ITF04 = pickform.get('OGA01')
    

    #判斷是否已經有上傳掃描資料
    itfd.ISEQ = itfd.get_ISEQ()
    if itfd.ISEQ:
        itfd.ISEQ = itfd.ISEQ[0].get('ISEQ')
        itfd.DSEQ = itfd.get_DSEQ()[0].get('DSEQ')
    else:
        itfm.FACTORY_NO = beh
        itfm.USERNO = en
        itfm.UP_DATE = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
        itfm.ITF01 = log.TL02
        itfm.creat()#新增盤點序號
        time.sleep(0.5)
        itfd.ISEQ = itfm.get()[0].get('ISEQ')
        itfd.DSEQ = 0

    #新增掃描資料
    barcodedate = json.loads(request.POST.get('barcodedate'))
    for barcode in barcodedate:
        itfd.DSEQ += 1
        itfd.BARCODE = barcode['BARCODE']
        itfd.SPEC = barcode['BARCODE'][18:]
        itfd.creat()

    return JsonResponse('',safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')