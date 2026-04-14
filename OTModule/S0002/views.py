from django.shortcuts import render,HttpResponse
from django.http import JsonResponse
from main.views import user_require
from datetime import datetime, timedelta
from S0002 import model
import logging
import json, threading, time
from django.views.decorators.csrf import csrf_exempt
from model.Common import Common
from itertools import groupby
from operator import itemgetter
from reportlab.lib import colors
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from reportlab.lib.units import cm
from reportlab.lib.pagesizes import A4
from reportlab.platypus import Table, TableStyle
from reportlab.pdfgen import canvas
from io import BytesIO
import hmac
import hashlib
import os
from django.conf import settings

# Create your views here.

programName = 'S0002'

log_filename = 'python-'+ datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='C:\\Logs\\Test\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')
@user_require
def main(request):
    if request.method == 'GET':
        comp = request.session.get('comp', '')
        logging.info('-----------comp--------------')
        logging.info(comp)
        userrgt = request.session.get('user_permissions', [])
        #userrgt.sort(key=itemgetter('moduno', 'modudesc'))

        # **使用 groupby() 進行分組**
        grouped_data = {
            key: list(items)
            for key, items in groupby(userrgt, key=itemgetter('moduno', 'modudesc'))
        }
        menustr=""
        menustr = Common.getmenu(grouped_data)
        return render(request,'S0002.html',{"menustr": menustr,"comp":comp})

def apuquoti(request):
    no = request.POST.get('no', None)
    logging.info( 'apuquoti:' + request.POST['no'])
    request.POST['no']
    if(no) :
        dataLsit = model.apuquotno(no)
        logging.info( 'apuquoti:' + no)
    else:
        dataLsit = model.apuquoti()
        logging.info( 'apuquoti: no quot')
    return JsonResponse(dataLsit, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

def areainfo(request):
    
    dataLsit = model.areainfo()
    return JsonResponse(dataLsit, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    
def odquoth(request):
    comp = request.session.get('comp', '')
    billno = request.POST.get('billno', '')
    date = request.POST.get('date', '')
    edate = request.POST.get('edate', '')
    #no = request.POST.get('no', None)
    dataLsit = list()
    dataLsit = model.odquoth(comp,date,edate)
    logging.info('-----------------------apuquoth-----------------------')
    logging.info(dataLsit)
    return JsonResponse(dataLsit, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')   

def odquoti(request):
    billno = request.POST.get('billno', '')
    #no = request.POST.get('no', None)
    dataList = list()
    if billno :
        dataList = model.odquoti(billno)
    logging.info('-----------------------odquoti-----------------------' +billno)
    logging.info(dataList)
    return JsonResponse(dataList, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')   

def odquothlist(request):
    logging.info('-----------------------odquothlist-----------------------' )
    comp = request.session.get('comp', '')
    body_unicode = request.body.decode('utf-8')
    body_data = json.loads(body_unicode)
    billno = body_data.get("billno")
    
    #billno = request.POST.get('billno', '')
    logging.info(comp )
    logging.info(billno )
    #no = request.POST.get('no', None)
    dataList = list()
    if billno :
        ls = model.odquothlist(comp,billno)
        logging.info(len(ls))
        if len(ls)>0:
            dataList = ls[0]
            logging.info(dataList )
    logging.info(dataList)
    return JsonResponse(dataList, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')  
    
@user_require
def selcurcode(request):
    if request.POST['case'] == '1':
        result = model.selcurcode()
        return JsonResponse(result,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
    else:
        return JsonResponse(null,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')

@user_require
def seltaxcode(request):
    if request.POST['case'] == '1':
        result = model.seltaxcode()
        return JsonResponse(result,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
    else:
        return JsonResponse(null,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
        

@user_require
def trademode(request):
    if request.POST['case'] == '1':
        result = model.trademode()
        return JsonResponse(result,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
    else:
        return JsonResponse(null,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
        
@user_require
def PUEdit(request):
    if request.method == 'GET':
        no =request.GET.get('no', None)
        logging.info('no:' +no)
        user = request.user
        return render(request,'PU001/PUEdit.html',{'no': no,'user':user})
        
        
@user_require
def DIV(request):
    if request.method == 'GET':
        return render(request,'PU001/DIV.html')
        
@user_require
def Getfant(request):
    if request.method == 'GET':
        return render(request,'PU001/PUResource_fant.xml')

@csrf_exempt
def SaveData(request):
    logging.info("SaveData======")
    
    payload = json.loads(request.body.decode("utf-8"))
    columns = ["odquotno","dodt","doby","duedt","custno","curcode","taxtype","taxrate","remark","osum","otax","otot","shipaddr","compid","paycode"]
    form_values = {}
    
    date = payload.get("date")
    en = payload.get("en")
    form = payload.get("form", {})
    for cname in columns:
        form_values[cname] = form.get(cname, "")
    for k, v in form_values.items():
        logging.info(f"{k}: {v}")    
    detail = payload.get("detail", [])
    sql = f""""insert aodordquoth(odquotno,dodt,doby,duedt,custno,curcode,taxtype,taxrate,remark,osum,otax,otot,shipaddr,compid,paycode) 
                        values('{0}','{1}','{2}','{3}','{4}','TWD','{5}',1.05,'{6}',{7},{8},{9},'{10}','{11}','{12}') """
    logging.info(form)
    logging.info(detail)
    time.sleep(2)    
    return JsonResponse("OK", safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    
def data(request):
    dict_db = model.data()
    return JsonResponse(dict_db, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

def upData(request):
    model.upData(request.POST['id'],request.POST['Vtypevalue'],request.user)
    return HttpResponse(1)
    
cm_to_pt = 28.34
page_width = 21.5 * cm_to_pt
page_height = 14.00 * cm_to_pt
@csrf_exempt
def showReport(request):

    logging.info('--------ReportLab----------')
    comp = request.session.get('comp', '')
    
    #shipno = request.get('otno')
    shipno =request.POST.get('otno', None)
    #oga01 = request.POST.get('shipno','')
    buffer = BytesIO()
        
    logo_path = os.path.join(settings.BASE_DIR, "icon", "Kingrich.png")
    title = "報價單"
    logging.info(logo_path + comp)
    #oga01 ='CX501-25090526' #'YM041-25090105'
    logging.info(shipno)
    if shipno :
        c = canvas.Canvas(buffer, pagesize=(page_width, page_height))
        pdfmetrics.registerFont(TTFont('MSJH', 'D:/fonts/msjh.ttf'))
        pdfmetrics.registerFont(TTFont('MSJH-Bold', 'D:/fonts/msjhbd.ttc')) # 粗體
        for oga01 in shipno.split(","):
            imnud06 = oga01
            Rhead = model.getHead(comp,oga01)
            details = model.getDetail(comp,oga01)
            #logging.info(Rhead)
            #logging.info(details)
            OGBorIMN(Rhead, details, c,  page_width, page_height, logo_path)
        
        c.save()
        pdf_bytes = buffer.getvalue()
        buffer.close()
        filename = "ReportLab_" + datetime.now().strftime("%Y%m%d%H%M%S") + ".pdf"
        response = HttpResponse(pdf_bytes, content_type="application/pdf")
        response["Content-Disposition"] = f'inline; filename="{filename}"'
        return response
    else:
        c = canvas.Canvas(buffer)
        c.drawString(100, 750, "本次查詢無資料")
        c.showPage()
        c.save()

        pdf_bytes = buffer.getvalue()
        buffer.close()

        response = HttpResponse(pdf_bytes, content_type="application/pdf")
        response["Content-Disposition"] = 'inline; filename="empty_report.pdf"'
        return response

def draw_header(c, ogas, page_width, page_height, logo_path):
    # LOGO
    #pf = model.getFormno(oth['odquotno'])
    logging.info('----------ogas--------------')
    logging.info(ogas)
    title = "KingRich有限公司-報價單"
    c.drawImage(logo_path, x=0.4*cm, y=12.5*cm, width=2*cm, height=1*cm, mask='auto')
    c.setFillColor(colors.navy)
    c.setFont("MSJH-Bold", 18)
    c.drawCentredString(page_width / 2, page_height - 30, title)
    c.setFont("MSJH", 12)
    c.drawString(10, page_height - 60,  f"報價單號: {ogas.get('otquotno','')}")
    c.drawString(10, page_height - 78,  f"客戶: {ogas.get('vendname','')}")
    c.drawString(10, page_height - 96,  f"電話: {ogas.get('vendtel','')}")
    c.drawString(10, page_height - 110, f"送貨地址: {ogas.get('shipaddr','')}")

    c.drawString(410, page_height - 78, f"承辦日: {ogas.get('dodt','')}")
    #c.drawString(410, page_height - 96, "經辦人: " + ogas['OGAUD03'])
    #c.drawString(410, page_height - 104, "聯絡電話: " + ogas['OGAUD03'])
    
jsonval = """
{
	"Reportname":"報價單",
	"Compname":"KingRich有限公司",
	"Compno":"compname",
	"Compfont":"18",
	"CompBlod":0,
	"Compx": 280,
	"Compy":360,
	"Ctelname":"電話",
	"Ctelfont":"14",
	"Ctelno":"comtel",
	"CtelBlod":0,
	"Ctelx": 280,
	"Ctely":360,
	"Cfaxname":"傳真",
	"Cfaxfont":"14",
	"Cfaxno":"comfax",
	"CfaxBlod":0,
	"Cfaxx": 280,
	"Cfaxy":360,
	"Billname":"單號",
	"Billno":"otquotno",
	"Billfont":"14",
	"BillBlod":0,
	"Billx": 10,
	"Billy":330,
	"Custname":"客戶",
	"Custno":"vendname",
	"Custfont":"14",
	"CustBlod":0,
	"Custx": 10,
	"Custy":310,
	"Telname":"電話",
	"Telno":"vendtel",
	"Telfont":"14",
	"TelBlod":0,
	"Telx": 10,
	"Tely":290,
	"Addrname":"送貨地址",
	"Addrno":"shipaddr",
	"Addrfont":"14",
	"Addrblod":0,
	"Addrx": 10,
	"Addry":270,
	"Dodtname":"承辦日",
	"Dodtno":"dodtno",
	"Dodtfont":"14",
	"Dodtblod":0,
	"Dodtx": 400,
	"Dodty":330,
	"dobyname":"承辦人",
	"dobyno":"dobyname",
	"dobyfont":"14",
	"dobyblod":0,
	"dobyx": 400,
	"dobyy":310,
	"movetelname":"聯絡電話",
	"movetelno":"movetel",
	"movetelfont":"14",
	"movetelblod":0,
	"movetelx": 400,
	"movetely":290,
	"detail":{"sortno":"項次","areaname":"區域","partdesc":"產品名稱","sizes":"規格","unit":"單位","qty":"數量","oprice":"單價","osum":"金額","remark":"備註"}
}
"""

# 處理單一分組 (單身資料)
def OGBorIMN(Ogalist, details, c,  page_width, page_height, logo_path):
    #draw_header(c, Ogalist, page_width, page_height, logo_path)
    logging.info('---------------Ogalist------------------')
    logging.info(Ogalist)
    # 表格標題
    #data = [["品號", "品名", "數量", "重量"]]
    header = ["項次","區域","產品", "規格", "單位","數量","單價","金額","備註"]
    fields = ["sortno", "partno", "partdesc", "sizes", "unit", "qty", "oprice", "osum"]

    # 加入資料列
    data = [header] 
    for row in details:
        nrow = [row.get(f, "") if row.get(f) is not None else "" for f in fields]
        #if Ogalist['oga01'] != Ogalist['imnud06']:
        #    nrow.append(Ogalist['oga01'])
        #elif Ogalist['oga01'][1:5]=="M041" or Ogalist['oga01'][1:5]=="M045":
        #    nrow.append( "不刷標")
        #else:
        #    nrow.append("")
        data.append(nrow)    
    #logging.info()
    
    col_widths = [58, 152, 27, 33, 74, 66, 43, 44, 90]
    
    rows_per_page = 11  # 每頁顯示 10 筆
    page_width, page_height = c._pagesize
    c.setFillColor(colors.darkcyan)
    for i in range(0, len(data)-1, rows_per_page):
        # --- 單頭 (固定標題區) ---
        #draw_header(c)
        draw_header(c, Ogalist[0], page_width, page_height, logo_path)
        # --- 當前頁資料 (含表頭) ---
        page_data = [data[0]] + data[i+1:i+1+rows_per_page]

        # --- 建表格 (用 page_data，而不是 data) ---
        #logging.info (page_data)
        table = Table(page_data, colWidths=col_widths, rowHeights=20)
        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.grey),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("ALIGN", (0, 0), (0, -1), "LEFT"),   # 第一欄靠左
            ("ALIGN", (1, 0), (1, -1), "LEFT"),   # 第二欄靠左
            ("ALIGN", (3, 0), (3, -1), "RIGHT"),     # 第 4 欄靠右
            ("ALIGN", (7, 0), (7, -1), "RIGHT"),     # 第 9 欄靠右 (索引從 0 開始)
            ("GRID", (0, 0), (-1, -1), 0.3, colors.black),
            ("FONTSIZE", (0, 0), (-1, -1), 10),
            ("FONTNAME", (0, 0), (-1, -1), "MSJH"),
            ("BOTTOMPADDING", (0, 0), (-1, 0), 5),
        ]))

        # --- 表格位置 ---
        y_start = page_height - 120
        table_width, table_height = table.wrap(0, 0)
        table.drawOn(c, 10, y_start - table_height)

        # --- 總計 (僅最後一頁才顯示) ---
        #if i + rows_per_page >= len(data)-1:
            #C1 = col_widths[0]+col_widths[1]+col_widths[2]+5
            #C2 = C1+col_widths[3]
            #C3 = C2+col_widths[4]+col_widths[5]+col_widths[6]+col_widths[7]
            #c.setFont("MSJH", 12)
            #c.drawRightString(C1, y_start - table_height - 15, "共計")
            #c.drawRightString(C2, y_start - table_height - 15, f"{int(TOGBUD08)}")
            #c.drawRightString(C3, y_start - table_height - 15, f"{int(TOGB912)}")
            #c.drawRightString(110, y_start - table_height - 15, f"送至: {Ogalist['OCC02']}")

        # --- 換頁 ---
        c.showPage()