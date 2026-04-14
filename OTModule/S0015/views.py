from django.shortcuts import render,HttpResponse
from django.http import JsonResponse
import json,threading
import time, datetime
from main.views import user_require
from S0015 import model
from model import KR_SMfactor
import logging
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import PatternFill
from openpyxl.styles import Font
from openpyxl.styles import NamedStyle, Alignment
from openpyxl.styles import Border, Side
#from openpyxl.worksheet.page import PageSetup

# Create your views here.
programName = 'S0015'
log_filename = 'S0015-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\python\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')
                        
#網站入口
@user_require
def main(request):
    if request.method == 'GET':
        return render(request,'S0015.html')


def SaveData(request):
    logging.info('----------SaveData--------')
    if request.POST.get('data') != '[]':
        prdate = request.POST.get('date', None)
        cardata = request.POST.get('cardata', None)
       
        en = request.POST.get('en', None)

        obj = json.loads(request.POST['data'])
        
        df = pd.DataFrame(obj)
        grouped = df.groupby(['OGB01', 'TA_OGA021'])
        sqltemp = "UPDATE kv.oga_file SET TA_OGA021 = :ta_oga021 WHERE OGA01 = :oga01"
        sqllist=[]
        for (ogb01, ta_oga021), group in grouped:
            ldata = (str(ta_oga021),str(ogb01))
            sqllist.append(ldata)
        logging.info(sqllist)    
        if sqllist :
            model.up_TAOGA021(sqltemp,sqllist)
        

    return HttpResponse(1)
    
def shipline(request):
    if request == '':
        return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    oga41=""
    logging.info('-------------shipline--------------')
    
    #data = json.loads(request.body)
    #en_value = data.get('en', None)
    #logging.info(en_value)
    showinfo=model.shipline()
    rowdata = {'OBZ01': '', 'OBZ02': 'All', 'OBZ04': ''}
    showinfo.insert(0, rowdata)
    
    return JsonResponse(showinfo, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

def CountData(request):
    if request.POST['date'] == '':
        return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    logging.info('----------CountData----------')
    oga41=""
    sline = request.POST['sline']            
    gen02 = request.POST.get('gen02', '')
    ls = model.CountData(request.POST['date'],sline,gen02)
    
    logging.info(ls)
    return JsonResponse(ls, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    
def shippingData(request):
    #if request.POST['en'] == '':
    #    return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    oga41=""
    if request.POST['en']==None:
        beh_no=""
    else:
        beh_no = request.POST['en']
    if (beh_no == "N" or beh_no == "I"):
        oga41 = "C10119"
    elif (beh_no == "G"):
        oga41 = "C10021"
    elif (beh_no == "Y"):
        oga41 = "C10023"
    elif (beh_no == "D"):
        oga41 = "C20003"
    sline = request.POST['sline']            
    gen02 = request.POST.get('gen02', '')
    ls = model.ShipData(request.POST['date'],sline,gen02)
    logging.info('----------shippingData----------')
    logging.info(ls)
    return JsonResponse(ls, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    
def download(request):
    if request.POST['date'] == '':
        return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    oga41=""
    sline = request.POST['sline']  
    gen02 = request.POST.get('gen02', '')
    picklist = model.ShipData(request.POST['date'],sline,gen02)
    #columns = ['GEN02', 'OGB01', 'OGA032', 'OGB06', 'OGBUD08', 'OGB912', 'OGB910', 'TAOCC014', 'TA_OGA021','OGA47']
    columns = ['GEN02','OGAUD04DESC', 'OGB01', 'OGA032', 'OGB06', 'OGBUD08', 'OGB912','OGBUD02', 'OGB910', 'TAOCC014', 'TA_OGA021','OGA47','TAOCC024','OGA41']

    # 過濾字典中的指定鍵
    newlist = [{key: d[key] for key in columns} for d in picklist]
    logging.info('--------------------picklist----------------------------')
    logging.info(picklist)
    
    totOGBUD08 = sum(d['OGBUD08'] for d in newlist)
    totOGB912 = sum(d['OGB912'] for d in newlist)
    # ldata include columns name the same with columns
    ldata = {'GEN02': '','OGAUD04DESC':'','OGB01': '','OGA032': '','OGB06': '','OGBUD08': totOGBUD08,'OGB912': totOGB912,'OGBUD02':'','OGB910': '','TAOCC014': '','TA_OGA021': '','OGA47':'','TAOCC024':'','OGA41':''}
    
    newlist.append(ldata)
    
    if (newlist):
        output_file = generate_excel(newlist,"")
        list1 = {"url": output_file,"status":"200"}
    else:
        list1 = {"url": "","status":"200"}
    return JsonResponse(list1, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    
def download1(request):
    if request.POST['date'] == '':
        return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    oga41=""
    sline = request.POST['sline']  
    gen02 = request.POST.get('gen02', '')
    
    picklist = model.CountData(request.POST['date'],sline,gen02)
    columns = ['GEN02','OGAUD04DESC','OGB01', 'OGA032', 'OGBUD08', 'OGB912','OGBUD02', 'OGB910', 'TAOCC014', 'TA_OGA021','OGA47','TAOCC024']

    # 過濾字典中的指定鍵
    newlist = [{key: d[key] for key in columns} for d in picklist]
    totOGBUD08 = sum(d['OGBUD08'] for d in newlist)
    totOGB912 = sum(d['OGB912'] for d in newlist)
    ldata = {'GEN02': '','OGAUD04DESC':'','OGB01': '','OGA032': '','OGBUD08': totOGBUD08,'OGB912': totOGB912,'OGBUD02':'','OGB910': '','TAOCC014': '','TA_OGA021': '','OGA47':'','TAOCC024':''}
    newlist.append(ldata)
    
    if (newlist):
        output_file = generate_excel(newlist,"1")
        list1 = {"url": output_file,"status":"200"}
    else:
        list1 = {"url": "","status":"200"}
    return JsonResponse(list1, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

def generate_excel(datalist,stype):

    output_file = "DispatchOrder" + datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.xlsx") 
    #date_object = datetime.datetime.strptime(immud13, '%Y-%m-%d') + timedelta(days=1)
    yellowhead = "A1:N1"
    workbook = Workbook()
    if stype=="":
        #herder =["員工","單號","帳款客戶","品項","件數","重量","單位","區域","交貨時間","車號"]
        herder =["運送1","運送2","單號","帳款客戶","品項","件數","重量","標籤單位","單位","區域","交貨時間","車號","送貨備註","起運地"]
    else:
        herder =["運送1","運送2","單號","帳款客戶","件數","重量","標籤單位","單位","區域","交貨時間","車號","送貨備註"]
        yellowhead ="A1:L1"
    sheet = workbook.active
    #sheet.page_setup.paperSize = "A4" 
    
    if datalist :
        header_row = list(datalist[0].keys())
        sheet.append(herder)
        srow = 0
        
    # Write the list to the sheet
        for item  in datalist:
            row_data = [item[key] for key in header_row]
            sheet.append(row_data)
            srow +=1
        srow +=1  
        sheet.column_dimensions["A"].width = 12
        sheet.column_dimensions["B"].width = 10
        sheet.column_dimensions["C"].width = 17
        sheet.column_dimensions["D"].width = 15
        sheet.column_dimensions["E"].width = 30
        sheet.column_dimensions["F"].width = 9
        sheet.column_dimensions["G"].width = 11
        sheet.column_dimensions["H"].width = 11
        sheet.column_dimensions["I"].width = 16
        sheet.column_dimensions["J"].width = 16
        sheet.column_dimensions["K"].width = 16
        sheet.column_dimensions["L"].width = 22
        sheet.column_dimensions["M"].width = 12
        sheet.column_dimensions["N"].width = 12
       # sheet.column_dimensions["H"].width = 18
        #Header高度
        sheet.row_dimensions[1].height = 22
        font = Font(bold=True, size=14)
        for cell in sheet[1]:
            cell.font = font
            
        #head Color
        fill_gen = PatternFill("solid", start_color="FFFF00")
        lightblue = PatternFill(start_color="d5e4e8", end_color="d5e4e8", fill_type="solid")
        
        for row in sheet[yellowhead]:
            for cell in row:
                cell.fill = fill_gen
                
        #detail 高度
        for i in range(2, 3601):
            sheet.row_dimensions[i].height = 22
            if stype=="" and sheet[f"N{i}"].value == "C10124":  # OGA41列 (N列)
                sheet[f"A{i}"].fill = lightblue  
                sheet[f"B{i}"].fill = lightblue  
                sheet[f"C{i}"].fill = lightblue  
                sheet[f"D{i}"].fill = lightblue  
                sheet[f"E{i}"].fill = lightblue  
                sheet[f"N{i}"].fill = lightblue  
                
        font = Font(name='Arial', size=14, bold=False, italic=False, color='000080')                
        sheet.cell(2,900).font = font
        
        ud_border = Border(
            top=Side(style='thin'),
            bottom=Side(style='thin')
        )
        thin_border = Border(
            left=Side(style='thin'),
            right=Side(style='thin'),
            top=Side(style='thin'),
            bottom=Side(style='thin')
        )
        left_border = Border(
            left=Side(style='thin')  
        )
        top_border = Border(
              top=Side(style='thin')
        )
        right_border = Border(
            right=Side(style='thin')  
        )
        
        down_border = Border(
            bottom=Side(style='thin')  
        )
        for row in sheet.iter_rows(min_row=1, max_row=srow-1, min_col=1, max_col=len(herder)):
            for cell in row:
                cell.border = thin_border        
        
        font = Font(name='Arial', size=12, bold=True, italic=False, color='000080')    
        sheet.row_dimensions[srow+6].height =30
        sheet.merge_cells(start_row=srow+6, start_column=1, end_row=srow+6, end_column=2)
        sheet.cell(srow+1,1).border = top_border
        sheet.cell(srow+1,12).border = top_border
        sheet.cell(srow+6,1).font = font
        sheet.cell(srow+6,1,"營業所主管簽核")    
        sheet.cell(srow+6,1).border = thin_border
        sheet.cell(srow+6,2).border = ud_border
        sheet.cell(srow+6,3).border = thin_border
        sheet.cell(srow+6,4).font = font
        sheet.cell(srow+6,4,"稽核人")
        sheet.cell(srow+6,4).border = thin_border
        sheet.cell(srow+6,5).border = thin_border
        sheet.cell(srow+6,6).font = font
        sheet.cell(srow+6,6,"運送者")
        sheet.cell(srow+6,6).border = thin_border
        sheet.cell(srow+6,7).border = ud_border
        sheet.cell(srow+6,8).border = ud_border
        sheet.cell(srow+6,9).font = font
        sheet.cell(srow+6,9,"倉管員")
        sheet.cell(srow+6,9).border = thin_border
        sheet.cell(srow+6,10).border = thin_border
        sheet.cell(srow+6,11,"K-SR5-040-02")
        sheet.cell(srow+6,11).border = thin_border
        sheet.cell(srow+6,12).border = top_border
        
        datamemo = [
            "說明：",
            "1. 每日裝載肉品前確認車廂執行預冷，打勾確認。碁富須預冷至5℃。",
            "2. 出車前自行檢查車體、車廂清潔後，打勾確認。",
            "3. 註記說明:A:空車 B:半車+檔版 C:大車滿載.卸貨後,車子剩空籃、無肉品註記A. 26T大車依載貨狀況註記A B C ",
            "4. 每日運送任務完成後，將本表送交營業所主管指定人員稽核。"
        ]
        
        
        for col in range(1, 13):  
            cell = sheet.cell(row=srow + 1, column=col)
            cell.border = top_border
            cell = sheet.cell(row=srow + 5, column=col)
            cell.border = down_border
        
        font = Font(name='Arial', size=12, bold=False, italic=False, color='000080')                
        
        for i, text in enumerate(datamemo, start=srow + 1):  
            sheet.cell(i,1).font = font
            sheet.cell(row=i, column=1, value=text)
            sheet.cell(i,1).border =left_border
            sheet.cell(i,12).border =right_border
        
        
            
        #output_file_path = os.path.join('media', output_file)
        output_file_full_path = 'D:\\ReportWeb\\UploadFile\\'+ output_file
        logging.info('------------------------output_file_full_path--------------------')
        logging.info(output_file_full_path) 
        
        
        workbook.save(output_file_full_path)
        return output_file    
    return ""
    