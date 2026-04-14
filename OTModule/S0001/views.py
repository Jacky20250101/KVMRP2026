from django.shortcuts import render,HttpResponse
from django.http import JsonResponse
from django.http import FileResponse
import json,threading
import os
from io import BytesIO
from django.conf import settings
import logging, datetime
from main.views import user_require
from S0001 import model
from model.Common import Common
from itertools import groupby
from operator import itemgetter
from collections import defaultdict
from fpdf import FPDF
from openpyxl.utils import get_column_letter
from openpyxl.styles import Alignment, Font, Border, Side
from openpyxl import Workbook
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.platypus import Table, TableStyle
from reportlab.lib import colors
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from reportlab.lib.units import cm

# Create your views here.
programName = 'S0001'
log_filename = 'APIScan-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\python\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')
                        
#網站入口
@user_require
def main(request):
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
        return render(request,'S0001.html',{"menustr": menustr})

def Report(request):
    logging.info('-------------Report----------')
    output_dir = r"D:\Excel"
    df = model.getordquot("123456")  # 取得資料
    # ---------------- Excel ----------------
    #excel_file = "quotation_report.xlsx"
    filename = "quotation" + datetime.datetime.now().strftime("%Y%m%d%H%M%S") +".xlsx" 
    
    excel_file = os.path.join(output_dir, filename)
    wb = Workbook()
    ws = wb.active
    ws.title = "報價單"

    # 樣式設定
    bold_font = Font(bold=True)
    center_align = Alignment(horizontal='center', vertical='center')
    thin_border = Border(left=Side(style='thin'), right=Side(style='thin'),
                         top=Side(style='thin'), bottom=Side(style='thin'))

    row = 1
    dfrow = df[0]
    logging.info(df)
    logging.info(dfrow)
    # 標題
    ws.merge_cells("A1:B1")
    ws["A1"] = "報價單"
    ws.merge_cells("C1:G1")
    ws["C1"] = dfrow['compname']
    ws["A1"].font = Font(bold=True, size=22)
    ws["C1"].font = Font(bold=True, size=16)
    ws.row_dimensions[1].height = 42

    # 公司地址 / 電話 / 傳真
    row += 1
    ws.merge_cells(f"A{row}:B{row}")
    ws.merge_cells(f"C{row}:G{row}")
    ws[f"C{row}"] = f"地址: {dfrow['compaddr']}"
    ws[f"A{row}"].font = ws[f"C{row}"].font = Font(size=14)

    row += 1
    ws.merge_cells(f"A{row}:B{row}")
    ws.merge_cells(f"C{row}:G{row}")
    ws[f"A{row}"] = f"電話: {dfrow['comtel']}"
    ws[f"C{row}"] = f"傳真: {dfrow['comfax']}"
    ws[f"A{row}"].font = ws[f"C{row}"].font = Font(size=14)

    # 客戶資訊
    row += 1
    ws.merge_cells(f"A{row}:B{row}")
    ws.merge_cells(f"C{row}:G{row}")
    ws[f"A{row}"] = f"客戶: {dfrow['vendname']}"
    ws[f"C{row}"] = f"日期: {dfrow['dodt']}" 
    ws[f"A{row}"].font = ws[f"C{row}"].font = Font(size=14)

    row += 1
    ws.merge_cells(f"A{row}:B{row}")
    ws.merge_cells(f"C{row}:G{row}")
    ws[f"C{row}"] = f"報價單號: {dfrow['puquotno']}"
    ws[f"A{row}"].font = ws[f"C{row}"].font = Font(size=14)

    row += 1
    ws.merge_cells(f"A{row}:B{row}")
    ws.merge_cells(f"C{row}:G{row}")
    ws[f"A{row}"] = f"客戶電話: {dfrow['vendtel']}" 
    ws[f"C{row}"] = f"傳真: {dfrow['vendfax']}" 
    ws[f"A{row}"].font = ws[f"C{row}"].font = Font(size=14)

    # 表頭
    row += 1
    headers = ["項目", "品名 / 規格 / 材質", "數量", "單位", "單價", "金額", "備註"]
    for col_idx, h in enumerate(headers, start=1):
        cell = ws.cell(row=row, column=col_idx, value=h)
        cell.font = Font(bold=True, size=16)
        cell.alignment = center_align
        cell.border = thin_border
    ws.row_dimensions[row].height = 32

    # 填資料
    row += 1
    for r in df:
        ws.cell(row=row, column=1, value= r['sortno'])
        ws.cell(row=row, column=2, value=f"{r['partno']} {r['partdesc']} {r['sizes']}")
        ws.cell(row=row, column=3, value=r['qty'])
        ws.cell(row=row, column=4, value=r['unit'])
        ws.cell(row=row, column=5, value=r['oprice'])
        ws.cell(row=row, column=6, value=r['osum'])
        # 設邊框
        for col in range(1,8):
            ws.cell(row=row, column=col).border = thin_border
        row += 1
    #ws.row_dimensions[i].height = 30

    # 總計
    total = int(dfrow['Tosum'])
    row += 1
    ws.cell(row=row, column=5, value="總計:")
    ws.cell(row=row, column=6, value=total)
    for col in range(5,7):
        ws.cell(row=row, column=col).border = thin_border

    # 備註
    row += 1
    ws.merge_cells(f"A{row}:G{row}")
    ws[f"A{row}"].font = Font(size=14)
    ws.row_dimensions[row].height = 60

    # 調整欄寬
    col_widths = [7, 66, 11, 10, 11, 12, 18]
    for idx, width in enumerate(col_widths, start=1):
        ws.column_dimensions[get_column_letter(idx)].width = width

    wb.save(excel_file)
    print(f"Excel 報表生成完成: {excel_file}")
    filename = "quotation_report" + datetime.datetime.now().strftime("%Y%m%d%H%M%S") +".pdf" 
    # ---------------- PDF ----------------
    #pdf_file = "quotation_report.pdf"
    pdf_file = os.path.join(output_dir, filename)
    
    pdf = FPDF()
    pdf.add_page()
    logo_path = os.path.join(settings.BASE_DIR, "icon", "logo.png")

    # 如果檔案存在，放上 logo
    if os.path.exists(logo_path):
        pdf.image(logo_path, x=6, y=5, w=36)
        
    pdf.add_font('MSJH', '', 'D:/fonts/msjh.ttf', uni=True)
    pdf.add_font('MSJH', 'B', 'D:/fonts/msjhbd.ttc', uni=True)  # Bold
    pdf.set_font('MSJH', 'B', 22)
    pdf.set_xy(40, 10)  # 起始座標
    pdf.cell(40, 10, "報價單", border=0, ln=0, align='L')
    pdf.set_font('MSJH', 'B', 18)
    pdf.cell(100, 10, f"{dfrow['compname']}", border=0, ln=0, align='L')
    pdf.ln(10)
    pdf.set_font('MSJH', '', 16)
    logging.info('-------------vendname----------')
    logging.info(dfrow['vendname'])
    sval = f"客戶: {dfrow['vendname']}"
    pdf.cell(0, 10, sval, 0,0 , align='L')
    pdf.ln(10)  # 每行空白 3mm
    sval = f"日期: {dfrow['dodt']}"
    pdf.cell(0, 10,sval  , ln=False,  align='L')
    y = pdf.get_y()
    pdf.set_xy(120,y)  # 設定文字起始座標
    sval = f"報價單號: {dfrow['puquotno']}"
    pdf.cell(0, 10, sval, 0,0, align='L')
    pdf.ln(10) 
    

    col_width = [13,65,28,30,30,30,35]
    # 表頭
    i=0
    headers_pdf = ["項目", "品名/規格/材質", "數量", "單位", "單價", "金額"]
    for h in headers_pdf:
        pdf.cell(col_width[i], 8, h, 1, 0, 'C')
        i+=1
    pdf.ln(8)

    # 填資料
    for r in df:
        start_x = pdf.get_x()
        start_y = pdf.get_y()

        # 前 6 列，高度 15
        pdf.cell(13, 15, str(r['sortno']), 'LRT', 0, 'C')
        pdf.cell(65, 15, f"{r['partno']} {r['sizes']}", 'LT', 0, 'L')
        pdf.cell(28, 15, str(r['qty']), 'LRT', 0, 'R')
        pdf.cell(30, 15, str(r['unit']), 'LRT', 0, 'C')
        pdf.cell(30, 15, str(r['oprice']), 'LRT', 0, 'R')
        pdf.cell(30, 15, str(r['osum']), 'LRT', 0, 'R')

        # partdesc 放在 partno+sizes 下方 (高度 15)
        pdf.set_xy(start_x + 13, start_y + 8)   # X: partno+sizes起點, Y: 往下15
        pdf.multi_cell(65, 15, f"{r['partdesc']}", '', align='L')

        # 左右空格補上框線
        pdf.set_xy(start_x, start_y + 12)
        pdf.cell(13, 6, "", 'LBR', 0)  # sortno 下方
        pdf.cell(65, 6, "", 'LRB', 0)  # qty 下方
        pdf.cell(28, 6, "", 'LRB', 0)  # unit 下方
        pdf.cell(30, 6, "", 'LRB', 0)  # oprice 下方
        pdf.cell(30, 6, "", 'LRB', 0)  # osum 下方
        pdf.cell(30, 6, "", 'BR', 0)
        pdf.ln(6)
    # 總計
    pdf.ln(2)
    pdf.cell(13, 6, "", "", 0)  # sortno 下方
    pdf.cell(65, 6, "", "", 0)  # qty 下方
    pdf.cell(28, 6, "", "", 0)  # unit 下方
    pdf.cell(30, 6, "", "", 0)  # oprice 下方
    pdf.cell(30, 6, "總計:", 1, 0)  # osum 下方
    pdf.cell(30, 6,  str(total), 1, 0)

    pdf.ln(6)

    # 備註
    #pdf.multi_cell(0, 6, f"備註: {dfrow['hremark']}")

    pdf.output(pdf_file)

    plist = {"resp": pdf_file}
    return JsonResponse(plist, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
   
   

cm_to_pt = 28.34
page_width = 21.5 * cm_to_pt
page_height = 14.00 * cm_to_pt

def ReportLab(request):
    buffer = BytesIO()
    #page_width, page_height = A4
    logo_path = os.path.join(settings.BASE_DIR, "icon", "Kingrich.png")
    title = "金豐盛食品股份有限公司-揀貨單"

    oga01 ='CX501-25090289' #'YM041-25090105'
    imnud06=oga01
    if oga01 :
        if oga01[1] == 'M':
            
            imnlist = model.getimnud06(oga01)
            Rhead = model.getIMM(imnlist[0]['IMNUD06'],imnlist[0]['IMN01'])
            oga01 = imnlist[0]['IMN01']
            imnud06 = imnlist[0]['IMNUD06']
            details = model.getIMN(imnlist[0]['IMNUD06'],imnlist[0]['IMN01'])
            logging.info(Rhead)
        else:
            Rhead = model.getOGA(oga01)
            details = model.getOGB(oga01)
        
        grouped = defaultdict(list)
        for item in details:
            key = (item['OGB01'], item['IMNUD06'])
            grouped[key].append(item)
        filtered_items = []
        logging.info('-------------details----------')
        logging.info(details)      
           
    else:
        oga01="YX501-25081407"

    if Rhead:
        OGAList = Rhead[0]
    # 建立 PDF

    c = canvas.Canvas(buffer, pagesize=(page_width, page_height))
    pdfmetrics.registerFont(TTFont('MSJH', 'D:/fonts/msjh.ttf'))
    pdfmetrics.registerFont(TTFont('MSJH-Bold', 'D:/fonts/msjhbd.ttc')) # 粗體
    for (OGB01, IMNUD06), group_items in grouped.items():
        TOGBUD08 = sum(item.get("OGBUD08", 0) or 0 for item in group_items)
        TOGB912 = sum(item.get("OGB912", 0) or 0 for item in group_items)
        headinfo={"OCC02": OGAList['OCC02'] ,"cust":OGAList['OGA04'] +f"({OGAList['OCC02']})","GED02":(OGAList.get('GED02') or ""  + OGAList.get('TA_OGA009') or "" )
                ,"oga01":OGB01,"imnud06":IMNUD06,"OGAUD03":(OGAList.get('OGAUD03_DESC') or "" ),"OGAUD04":(OGAList.get('OGAUD04_DESC') or "" ),"OGA69":OGAList['OGA69'],"OGA02":OGAList['OGA02'],"OAO06": (OGAList.get('OAO06') or "" )}
        logging.info('------------headinfo------')        
        logging.info(headinfo)        
        
        OGBorIMN(headinfo, group_items, c, TOGBUD08, TOGB912, page_width, page_height, logo_path)

    c.save()

    # 輸出
    pdf_bytes = buffer.getvalue()
    buffer.close()
    response = HttpResponse(pdf_bytes, content_type="application/pdf")
    response["Content-Disposition"] = 'inline; filename="report.pdf"'
    return response

def draw_header(c, Ogalist, page_width, page_height, logo_path):
    # LOGO
    pf = model.getFormno(Ogalist['oga01'])
    title = "金豐盛食品股份有限公司-揀貨單"
    c.drawImage(logo_path, x=0.4*cm, y=12.5*cm, width=2*cm, height=1*cm, mask='auto')
    c.setFillColor(colors.navy)
    c.setFont("MSJH-Bold", 18)
    c.drawCentredString(page_width / 2, page_height - 30, title)
    c.setFont("MSJH", 12)
    c.drawString(10, page_height - 60, "客戶: " + Ogalist['cust'])
    c.drawString(190, page_height - 60, "單別: " + pf[0]['PF01'])
    c.drawString(280, page_height - 60, "交運方式: " + Ogalist['GED02'])
    c.drawString(410, page_height - 60, "檢貨單號: " + Ogalist['imnud06'])
    c.drawString(10, page_height - 78, "運送者1: " + Ogalist['OGAUD03'])
    c.drawString(280, page_height - 78, "運送者2: " + Ogalist['OGAUD04'])
    c.drawString(410, page_height - 78, "揀貨日期: " + Ogalist['OGA69'])
    c.drawString(10, page_height - 96, "備註: " + Ogalist['OAO06'])
    c.drawString(410, page_height - 96, "出貨日期: " + Ogalist['OGA02'])
    c.setFont("MSJH", 10)
    c.drawString(10, 27, "主管:")
    c.drawString(160, 27, "營業:")
    c.drawString(300, 27, "倉儲:")
    c.drawString(450, 27, "提貨人:")
    c.setLineWidth(0.3)   # 單位是 pt (point)
    c.rect(5, 23, 20.5*cm, 0.6*cm, stroke=1, fill=0)
    c.drawString(40, 11, "程式編號:RF0160 ＊若有重複下單，造成庫存不足，請找營業所的物控處理。")
    c.setFont("MSJH", 9)
    c.drawString(500, 11, "1聯 營業     2聯 倉儲")


# 處理單一分組 (單身資料)
def OGBorIMN(Ogalist, details, c, TOGBUD08, TOGB912, page_width, page_height, logo_path):
    #draw_header(c, Ogalist, page_width, page_height, logo_path)

    # 表格標題
    #data = [["品號", "品名", "數量", "重量"]]
    header = ["產品編號", "品名規格", "標籤", "件數", "單位","批號","倉庫","重量","調撥單號"]
    fields = ["OGB04", "OGB06", "OGBUD02", "OGBUD08", "OGB913", "OGB092", "OGG09", "OGB912"]

    # 加入資料列
    data = [header] 
    for row in details:
        nrow = [row.get(f, "") if row.get(f) is not None else "" for f in fields]
        if Ogalist['oga01'] != Ogalist['imnud06']:
            nrow.append(Ogalist['oga01'])
        elif Ogalist['oga01'][1:5]=="M041" or Ogalist['oga01'][1:5]=="M041":
            nrow.append( "不刷標")
        else:
            nrow.append("")
        data.append(nrow)    
    #logging.info()
    
    col_widths = [62, 160, 32, 40, 33, 73, 46, 48, 93]
    
    rows_per_page = 11  # 每頁顯示 10 筆
    page_width, page_height = c._pagesize
    c.setFillColor(colors.darkcyan)
    for i in range(0, len(data)-1, rows_per_page):
        # --- 單頭 (固定標題區) ---
        #draw_header(c)
        draw_header(c, Ogalist, page_width, page_height, logo_path)
        # --- 當前頁資料 (含表頭) ---
        page_data = [data[0]] + data[i+1:i+1+rows_per_page]

        # --- 建表格 (用 page_data，而不是 data) ---
        logging.info (page_data)
        table = Table(page_data, colWidths=col_widths)
        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.grey),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("ALIGN", (0, 0), (0, -1), "LEFT"),   # 第一欄靠左
            ("ALIGN", (1, 0), (1, -1), "LEFT"),   # 第二欄靠左
            ("ALIGN", (3, 0), (3, -1), "RIGHT"),     # 第 4 欄靠右
            ("ALIGN", (8, 0), (8, -1), "RIGHT"),     # 第 9 欄靠右 (索引從 0 開始)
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
        if i + rows_per_page >= len(data)-1:
            total = sum([int(row[3]) for row in data[1:]])
            c.setFont("MSJH", 12)
            c.drawRightString(260, y_start - table_height - 15, "共計")
            c.drawRightString(300, y_start - table_height - 15, f"{int(TOGBUD08)}")
            c.drawRightString(490, y_start - table_height - 15, f"{int(TOGB912)}")
            c.drawRightString(110, y_start - table_height - 15, f"送至: {Ogalist['OCC02']}")

        # --- 換頁 ---
        c.showPage()   


def ReportLab002(request):
    logging.info('-------------ReportLab----------')
    #df = model.getordquot("123456")  
    #oga01 = request('oga01')
    oga01 ='YM041-25090105'
    imnud06=oga01
    if oga01 :
        if oga01[1] == 'M':
            
            imnlist = model.getimnud06(oga01)
            Rhead = model.getIMM(imnlist[0]['IMNUD06'],imnlist[0]['IMN01'])
            oga01 = imnlist[0]['IMN01']
            imnud06 = imnlist[0]['IMNUD06']
            details = model.getIMN(imnlist[0]['IMNUD06'],imnlist[0]['IMN01'])
            logging.info(Rhead)
        else:
            Rhead = model.getOGA(oga01)
            details = model.getOGB(oga01)
        
        grouped = defaultdict(list)
        for item in details:
            key = (item['OGB01'], item['IMNUD06'])
            grouped[key].append(item)
        filtered_items = []
        logging.info('-------------items----------')
        ##logging.info(grouped.items())
        

            
    else:
        oga01="YX501-25081407"    
    
    pf = model.getFormno(oga01)
    logging.info('----------------details-------------------')
    logging.info(details)
    if Rhead:
        OGAList = Rhead[0]
    # ==== PDF 輸出設定 ====
    output_dir = r"D:\Excel"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    filename = "ReportLab_" + datetime.datetime.now().strftime("%Y%m%d%H%M%S") + ".pdf"
    pdf_file = os.path.join(output_dir, filename)
    
    buffer = BytesIO()
    # ==== 註冊中文字型 ====
    pdfmetrics.registerFont(TTFont('MSJH', 'D:/fonts/msjh.ttf'))
    pdfmetrics.registerFont(TTFont('MSJH-Bold', 'D:/fonts/msjhbd.ttc')) # 粗體
    
    # ==== 中一刀紙張尺寸 ====
    

    #c = canvas.Canvas(pdf_file, pagesize=(page_width, page_height))
    c = canvas.Canvas(buffer, pagesize=(page_width, page_height))
    
    data = []

    for key, group_items in grouped.items():
            OGB01, IMNUD06 = key 
            smatch = [item for item in details if item['OGB01'] == OGB01 and item['IMNUD06']==IMNUD06 ]
            if smatch:
                headinfo={"cust":OGAList['OGA04'] +f"({OGAList['OCC02']})","PF01":(pf[0].get('PF01') or ""),"GED02":(OGAList.get('GED02') or ""  + OGAList.get('TA_OGA009') or "" )
                ,"oga01":OGB01,"imnud06":IMNUD06,"OGAUD03":(OGAList.get('OGAUD03_DESC') or "" ),"OGAUD04":(OGAList.get('OGAUD04_DESC') or "" ),"OGA69":OGAList['OGA69'],"OGA02":OGAList['OGA02']}
                TOGBUD08 = sum(item['OGBUD08'] for item in smatch if item['OGBUD08'] is not None)
                TOGB912 = sum(item['OGB912'] for item in smatch if item['OGB912'] is not None)
                OGBorIMN(headinfo,smatch,c,TOGBUD08,TOGB912)
            
    # ==== 單頭資訊 ====
    #title = "金豐盛食品股份有限公司-揀貨單"
    # ==== 單身資料範例 ====
    #header = ["產品編號", "品名規格", "標籤", "件數", "單位","批號","倉庫","重量","調撥單號"]
    #fields = ["OGB04", "OGB06", "OGBUD02", "OGBUD08", "OGB913", "OGB092", "OGG09", "OGB912", "IMNUD01"]
    
    #OGBorIMN(headinfo,details,c,TOGBUD08,TOGB912)
    
    

    # ---- 取得 PDF bytes ----
    pdf_bytes = buffer.getvalue()
    buffer.close()

    filename = "ReportLab_" + datetime.datetime.now().strftime("%Y%m%d%H%M%S") + ".pdf"
    response = HttpResponse(pdf_bytes, content_type='application/pdf')
    response['Content-Disposition'] = f'inline; filename="{filename}"'
    return response
    
def OGBorIMN01(Ogalist,details,c,TOGBUD08,TOGB912):
    # ==== 單頭資訊 ====
    logo_path = os.path.join(settings.BASE_DIR, "icon", "Kingrich.png")
    title = "金豐盛食品股份有限公司-揀貨單"

    # ==== 單身資料範例 ====
    header = ["產品編號", "品名規格", "標籤", "件數", "單位","批號","倉庫","重量","調撥單號"]
    fields = ["OGB04", "OGB06", "OGBUD02", "OGBUD08", "OGB913", "OGB092", "OGG09", "OGB912", "IMNUD01"]

    data = []
    for row in details:
        data.append([row.get(f, "") if row.get(f) is not None else "" for f in fields])
        if Ogalist['oga01'] != Ogalist['imnud06']:
            row['IMNUD01'] = Ogalist['oga01']
        elif Ogalist['oga01'][1:5]=="M041" or oga01[1:5]=="M045":
            row['IMNUD01'] = "不刷標"
    
    
    def draw_header(c):
        c.drawImage(logo_path, x=0.4*cm, y=12.5*cm, width=2*cm, height=1*cm, mask='auto')
        c.setFillColor(colors.navy)
        c.setFont("MSJH-Bold", 18)
        c.drawCentredString(page_width / 2, page_height - 30, title)
        c.setFont("MSJH", 12)
        c.drawString(10, page_height - 60, "客戶: " + Ogalist['cust'])
        c.drawString(190, page_height - 60, "單別: " + Ogalist['PF01'])
        c.drawString(280, page_height - 60, "交運方式: " + Ogalist['GED02'])
        c.drawString(410, page_height - 60, "檢貨單號: " + Ogalist['oga01'])
        c.drawString(10, page_height - 78, "運送者1: " + Ogalist['OGAUD03'])
        c.drawString(280, page_height - 78, "運送者2: " + Ogalist['OGAUD04'])
        c.drawString(410, page_height - 78, "揀貨日期: " + Ogalist['OGA69'])
        c.drawString(10, page_height - 96, "備註: " + Ogalist['OAO06'])
        c.drawString(410, page_height - 96, "出貨日期: " + Ogalist['OGA02'])
        c.setFont("MSJH", 10)
        c.drawString(10, 27, "主管:")
        c.drawString(160, 27, "營業:")
        c.drawString(300, 27, "倉儲:")
        c.drawString(450, 27, "提貨人:")
        c.setLineWidth(0.3)   # 單位是 pt (point)
        c.rect(5, 23, 20.5*cm, 0.6*cm, stroke=1, fill=0)
        c.drawString(40, 11, "程式編號:RF0160　＊若有重複下單，造成庫存不足，請找營業所的物控處理。")
        c.setFont("MSJH", 9)
        c.drawString(520, 11, "1聯 營業　  2聯 倉儲")
    data = [header] 
    
    #=IIF(Parameters!Param1.Value<>Parameters!Param2.Value
    #,Fields!OGB01.Value,switch(MID(Fields!OGB01.Value,2,4)="M041","不刷標",MID(Fields!OGB01.Value,2,4)="M045","不刷標"))
    logging.info(data)
    col_widths = [63, 160, 33, 43, 33, 73, 48, 48, 85]
    #col_widths = [page_width*0.11, page_width*0.26, page_width*0.08, page_width*0.08, page_width*0.10, page_width*0.12, page_width*0.1, page_width*0.09, page_width*0.18]
    rows_per_page = 11  # 每頁顯示 10 筆
    page_width, page_height = c._pagesize
    c.setFillColor(colors.darkcyan)
    for i in range(0, len(data)-1, rows_per_page):
        # --- 單頭 (固定標題區) ---
        draw_header(c)

        # --- 當前頁資料 (含表頭) ---
        page_data = [data[0]] + data[i+1:i+1+rows_per_page]

        # --- 建表格 (用 page_data，而不是 data) ---
        logging.info (page_data)
        table = Table(page_data, colWidths=col_widths)
        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.grey),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("ALIGN", (0, 0), (0, -1), "LEFT"),   # 第一欄靠左
            ("ALIGN", (1, 0), (1, -1), "LEFT"),   # 第二欄靠左
            ("ALIGN", (3, 0), (3, -1), "RIGHT"),     # 第 4 欄靠右
            ("ALIGN", (8, 0), (8, -1), "RIGHT"),     # 第 9 欄靠右 (索引從 0 開始)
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
        if i + rows_per_page >= len(data)-1:
            total = sum([int(row[3]) for row in data[1:]])
            c.setFont("MSJH", 11)
            c.drawRightString(260, y_start - table_height - 15, "共計")
            c.drawRightString(300, y_start - table_height - 15, f"{int(TOGBUD08)}")
            c.drawRightString(510, y_start - table_height - 15, f"{int(TOGB912)}")
            c.drawRightString(90, y_start - table_height - 15, f"送至: {OGAList['OCC02']}")

        # --- 換頁 ---
        c.showPage()
    
    c.save()

    # ---- 取得 PDF bytes ----
    
    #return response
    

def ReportLab0001(request):
    logging.info('-------------ReportLab----------')
    #df = model.getordquot("123456")  
    oga01="CX501-25090289"
    Rhead = model.getOGA(oga01)
    details = model.getOGB(oga01)
    pf = model.getFormno(oga01)
    logging.info(details)
    if Rhead:
        OGAList = Rhead[0]
    # ==== PDF 輸出設定 ====
    output_dir = r"D:\Excel"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    filename = "ReportLab_" + datetime.datetime.now().strftime("%Y%m%d%H%M%S") + ".pdf"
    pdf_file = os.path.join(output_dir, filename)
    logo_path = os.path.join(settings.BASE_DIR, "icon", "Kingrich.png")
    # ==== 註冊中文字型 ====
    pdfmetrics.registerFont(TTFont('MSJH', 'D:/fonts/msjh.ttf'))
    pdfmetrics.registerFont(TTFont('MSJH-Bold', 'D:/fonts/msjhbd.ttc')) # 粗體
    logging.info("272")
    # ==== 中一刀紙張尺寸 ====
    cm_to_pt = 28.3465
    page_width = 21.49 * cm_to_pt
    page_height = 14.00 * cm_to_pt

    c = canvas.Canvas(pdf_file, pagesize=(page_width, page_height))

    # ==== 單頭資訊 ====
    title = "金豐盛食品股份有限公司-揀貨單"
    customer = "客戶：王小明"
    company = "公司名稱：小明貿易有限公司"
    phone = "電話：02-12345678"
    logging.info("285")

    # ==== 單身資料範例 ====
    header = ["產品編號", "品名規格", "單位", "件數", "單位","批號","倉庫","重量","調撥單號"]
    fields = ["OGB04", "OGB06", "OGBUD02", "OGBUD08", "OGB913", "OGB092", "OGG09", "OGB912", "IMNUD01"]

    data = []


    rows_per_page = 5  # 中一刀每頁單身筆數
    logging.info("299")
    def draw_header(c):
        c.drawImage(logo_path, x=0.4*cm, y=12.5*cm, width=2*cm, height=1*cm, mask='auto')
        c.setFont("MSJH-Bold", 18)
        c.drawCentredString(page_width / 2, page_height - 30, title)
        c.setFont("MSJH", 12)
        c.drawString(10, page_height - 60, "客戶: " + OGAList['OGA04'] +f"({OGAList['OCC02']})" )
        c.drawString(190, page_height - 60, "單別: " + (pf[0].get('PF01') or ""))
        c.drawString(280, page_height - 60, "交運方式: " + (OGAList['GED02'] + OGAList.get('TA_OGA009') or "" ))
        c.drawString(410, page_height - 60, "檢貨單號: " + OGAList['OGA01'] )
        c.drawString(10, page_height - 78, "運送者1: " + (OGAList.get('OGAUD03_DESC') or "" ))
        c.drawString(280, page_height - 78, "運送者2: " + (OGAList.get('OGAUD04_DESC') or "" ))
        c.drawString(410, page_height - 78, "揀貨日期: " + OGAList['OGA69'])
        c.drawString(10, page_height - 96, "備註: " + (OGAList.get('OAO06') or "" ))
        #c.drawString(300, page_height - 90, "運送者2:" + (OGAList.get('OGAUD04_DESC') or "" ))
        c.drawString(410, page_height - 96, "出貨日期: " + OGAList['OGA02'])
        c.setFont("MSJH", 10)
        c.drawString(10, 27, "主管:")
        c.drawString(160, 27, "營業:")
        c.drawString(300, 27, "倉儲:")
        c.drawString(450, 27, "提貨人:")
        c.setLineWidth(0.3)   # 單位是 pt (point)
        c.rect(5, 23, 20.5*cm, 0.6*cm, stroke=1, fill=0)
        c.drawString(40, 11, "程式編號:RF0160　＊若有重複下單，造成庫存不足，請找營業所的物控處理。")
        c.setFont("MSJH", 9)
        c.drawString(520, 11, "1聯 營業　  2聯 倉儲")
    data = [header] 
    for row in details:
        data.append([row.get(f, "") if row.get(f) is not None else "" for f in fields])

    logging.info(data)
    col_widths = [63, 160, 36, 45, 35, 75, 50, 50, 100]
    #col_widths = [page_width*0.11, page_width*0.26, page_width*0.08, page_width*0.08, page_width*0.10, page_width*0.12, page_width*0.1, page_width*0.09, page_width*0.18]
    
    for i in range(0, len(data)-1, rows_per_page):
        # 單頭
        draw_header(c)

        # 當前頁資料
        page_data = [data[0]] + data[i+1:i+1+rows_per_page]

        # 計算表格列寬比例
        

        table = Table(data, colWidths=col_widths)
        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.grey),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),

            # 再覆蓋指定欄位
            ("ALIGN", (0, 0), (0, -1), "LEFT"),   # 第一欄
            ("ALIGN", (1, 0), (1, -1), "LEFT"),   # 第二欄YX501-25081407
            ("GRID", (0, 0), (-1, -1), 0.3, colors.black),
            ("FONTSIZE", (0, 0), (-1, -1), 10),
            ("FONTNAME", (0, 0), (-1, -1), "MSJH"),
            ("BOTTOMPADDING", (0, 0), (-1, 0), 5),
        ]))

        # 放置表格
        y_start = page_height - 100  # 表頭下方開始
        table_height = 20 * len(page_data)  # 每列約20pt高
        table.wrapOn(c, page_width, page_height)
        table.drawOn(c, 10, y_start - table_height)

        # 總計
        total = sum([int(row[3]) for row in page_data[1:]])
        c.setFont("MSJH-Bold", 18)
        c.drawRightString(page_width - 50, y_start - table_height - 20, f"合計： {total} 元")

        c.showPage()  # 換頁
    logging.info("348") 
    c.save()

    plist = {"resp": pdf_file}
    #return JsonResponse(plist, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    return send_file(pdf_file, mimetype='application/pdf',as_attachment=False, download_name=filename)

