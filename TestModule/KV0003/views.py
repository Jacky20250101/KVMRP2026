from django.shortcuts import render,HttpResponse
from django.http import JsonResponse
import json,time,threading

from model import KR_SMbarcode01

# Create your views here.
lock = threading.Lock()

def main(request):
    if request.method == 'GET':
        #t = threading.Thread(target=test,name='KV0003_main')
        #t.start()
        return render(request,'KV0003/main.html')


def getSMF(request):
    smb = KR_SMbarcode01.SMbarcode()
    smb.SM_DATE = request.POST.get('date')
    db_q = smb.getbarce()
    return JsonResponse(db_q, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

def I_SMB(request):
    smb = KR_SMbarcode01.SMbarcode()
    for row in json.loads(request.POST['data']):
        smb.SM_DATE = row['SM_DATE']
        smb.PR_NO = row['PR_NO']
        smb.BARCODE = row['BARCODE']
        smb.PR_OKW = row['PR_OKW']
        smb.beh_no = row['beh_no']
        #print(smb.__dict__)
        smb.creat()

    return HttpResponse(1)

def test():
    lock.acquire()
    for i in range(10):
        time.sleep(1)
        print(threading.current_thread().name,i)
    lock.release()