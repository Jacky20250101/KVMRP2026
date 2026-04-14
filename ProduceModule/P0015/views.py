from django.shortcuts import render, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
import json, threading, time, datetime
import numpy as np
import pandas as pd
import logging

from main.views import user_require
from model import KR_SMfactor, KV_PickCargo, KV_IMN_FILE
# from model import KR_ITFILE_D
from model import KR_PickForm, KV_OGA_FILE
from model import KV_IMM_FILE, KR_TaskLog, KR_SMbarcode01
from model import KR_SAGOOD, KV_GEN_FILE, KV_GED_FILE
from model import KV_OAC_FILE, KV_OCC_FILE, KV_IMA_FILE
from model import KR_SAGOODdatail
from P0015 import model
from openpyxl import Workbook
from openpyxl.styles import PatternFill
from openpyxl.styles import Font
from openpyxl.styles import NamedStyle, Alignment

# Create your views here.

programName = 'P0009'
log_filename = 'P0009-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\Test\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')


# lock = threading.Lock()
# semaphore = threading.Semaphore(3)#限制一次只能有3個threading

# 網站入口
@user_require
def main(request):
    if request.method == 'GET':
        return render(request, 'P0015/main.html')



@csrf_exempt
def getWorkHour(request):
    centerlist = list()
    wkno = request.POST.get('wkno')
    sdate = request.POST.get('date')
    #Sdate, WorkOrder, empid,gen02,STime1,ETime1
    slist = model.getworkhour(sdate,wkno)
    dlist = model.getclient(sdate,wkno)
    for item1 in slist:
        for item2 in dlist:
            if item1['WorkOrder'] == item2['WorkOrder'] and item1['empid'] == item2['empid'] and item1['STime1'] == item2['STime1'] and item1['ETime1'] != item2['ETime1']:
                item1['ETime2'] = item2['ETime1']
                centerlist.append(item1)
            
    logging.info(centerlist)
    return JsonResponse(centerlist, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')    

@csrf_exempt
def getBarcode(request):
    centerlist = list()
    en = request.POST.get('en')
    sdate = request.POST.get('date')
    beh=""
    if (en=="N" or en=="I"):
        beh="'N','I'"
    else:
        beh="'"+ en +"'"
    #Sdate, WorkOrder, empid,gen02,STime1,ETime1
    slist = model.getBarcode(sdate,beh)

    logging.info(slist)
    return JsonResponse(slist, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')    

def updtime(request):

    logging.info('---updtime----')
    time_format = "%H:%M"  # 这是 24 小时制的小时和分钟格式

    sdate = request.POST.get('date')
    endtime = request.POST.get('endtime')
    pickdata = json.loads(request.POST.get('pickdata'))
    for row in pickdata:
        if(is_valid_time_format(row['ETime1'],time_format) and row['ETime1']!= "00:00") :
            logging.info(row['WorkOrder'])
            logging.info(row['ETime1'])
    #logging.info(sdate)
    #logging.info(endtime)
    #logging.info(pickdata)
    
    time.sleep(0.5)
    return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
        
def is_valid_time_format(input_string, time_format):
    try:
        datetime.datetime.strptime(input_string, time_format)
        return True
    except ValueError:
        return False
        
def download(request):
    if request.POST.get('en') == '':
        return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    
    en = request.POST.get('en')
    sdate = request.POST.get('date')
    beh=""
    if (en=="N" or en=="I"):
        beh="'N','I'"
    else:
        beh="'"+ en +"'"
    #Sdate, WorkOrder, empid,gen02,STime1,ETime1
    picklist = model.getBarcode(sdate,beh)
    if (picklist):
        output_file = generate_excel(picklist)
        list1 = {"url": output_file,"status":"200"}
    else:
        list1 = {"url": "","status":"200"}
    return JsonResponse(list1, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

    

def generate_excel(datalist):
    
    output_file = "ProdOutput" + datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.xlsx") 
    #date_object = datetime.datetime.strptime(immud13, '%Y-%m-%d') + timedelta(days=1)
    
    workbook = Workbook()
    herder =["箱標籤","籃標籤","料號","名稱","批號","件數","重量","工單"]
        
    sheet = workbook.active
    if datalist :
        header_row = list(datalist[0].keys())
        sheet.append(herder)
    
        
    # Write the list to the sheet
        for item  in datalist:
            row_data = [item[key] for key in header_row]
            sheet.append(row_data)
          
        sheet.column_dimensions["A"].width = 24
        sheet.column_dimensions["B"].width = 24
        sheet.column_dimensions["C"].width = 14
        sheet.column_dimensions["D"].width = 40
        sheet.column_dimensions["E"].width = 16
        sheet.column_dimensions["F"].width = 8
        sheet.column_dimensions["G"].width = 10
        sheet.column_dimensions["H"].width = 18
        
                
        #Header高度
        sheet.row_dimensions[1].height = 22
        font = Font(bold=True, size=14)
        for cell in sheet[1]:
            cell.font = font
            
        number_style = NamedStyle(name="number_style")
        number_style.alignment = Alignment(horizontal="right")    
        number_style.number_format = '0,0.00'
        for col in ["G"]:
            for cell in sheet[col][1:]:  # 从第二行开始，因为第一行是标题行
                cell.style = number_style
    
        #head Color
        fill_gen = PatternFill("solid", start_color="FFFF00")
        for row in sheet["A1:H1"]:
            for cell in row:
                cell.fill = fill_gen
        #detail 高度
        for i in range(2, 3001):
            sheet.row_dimensions[i].height = 18
        
        font = Font(name='Arial', size=14, bold=False, italic=False, color='000080')                
        sheet.cell(2,550).font = font
        #output_file_path = os.path.join('media', output_file)
        output_file_full_path = 'D:\\ReportWeb\\UploadFile\\'+ output_file
        logging.info('------------------------output_file_full_path--------------------')
        logging.info(output_file_full_path) 
        
        
        workbook.save(output_file_full_path)
        return output_file    
    return ""

def CATdownload(request):
    if request.POST.get('en') == '':
        return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    
    en = request.POST.get('en')
    sdate = request.POST.get('date')
    beh=""
    if (en=="N" or en=="I"):
        beh="C10119"
    elif en=="Y":
        beh="C10023"
    elif en=="C":
        beh="C10021"
    list1=list()
    #Sdate, WorkOrder, empid,gen02,STime1,ETime1
    picklist = model.getShip(sdate,beh)
    if (picklist):
        output_file = CAT_excel(picklist)
        list1 = {"url": output_file,"status":"200"}
    else:
        list1 = {"url": "","status":"200"}
    return JsonResponse(list1, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

def CAT_excel(datalist):
    
    output_file = "ProdOutput" + datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.xlsx") 
    #date_object = datetime.datetime.strptime(immud13, '%Y-%m-%d') + timedelta(days=1)
    
    workbook = Workbook()
    herder =["出貨單號","客戶","運送者","料號","名稱","批號","件數","單位"]
        
    sheet = workbook.active
    if datalist :
        header_row = list(datalist[0].keys())
        sheet.append(herder)
    
        
    # Write the list to the sheet
        for item  in datalist:
            row_data = [item[key] for key in header_row]
            sheet.append(row_data)
          
        sheet.column_dimensions["A"].width = 24
        sheet.column_dimensions["B"].width = 20
        sheet.column_dimensions["C"].width = 16
        sheet.column_dimensions["D"].width = 14
        sheet.column_dimensions["E"].width = 32
        sheet.column_dimensions["F"].width = 16
        sheet.column_dimensions["G"].width = 12
        sheet.column_dimensions["H"].width = 10
        
                
        #Header高度
        sheet.row_dimensions[1].height = 22
        font = Font(bold=True, size=14)
        for cell in sheet[1]:
            cell.font = font
            
        number_style = NamedStyle(name="number_style")
        number_style.alignment = Alignment(horizontal="right")    
        number_style.number_format = '0,0.00'
        for col in ["G"]:
            for cell in sheet[col][1:]:  # 从第二行开始，因为第一行是标题行
                cell.style = number_style
    
        #head Color
        fill_gen = PatternFill("solid", start_color="FFFF00")
        for row in sheet["A1:H1"]:
            for cell in row:
                cell.fill = fill_gen
        #detail 高度
        for i in range(2, 3001):
            sheet.row_dimensions[i].height = 22
        
        font = Font(name='Arial', size=16, bold=False, italic=False, color='000080')                
        sheet.cell(2,550).font = font
        #output_file_path = os.path.join('media', output_file)
        output_file_full_path = 'D:\\ReportWeb\\UploadFile\\'+ output_file
        logging.info('------------------------output_file_full_path--------------------')
        logging.info(output_file_full_path) 
        
        
        workbook.save(output_file_full_path)
        return output_file    
    return ""