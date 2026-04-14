from django.shortcuts import render, HttpResponse
from django.http import JsonResponse
from datetime import datetime, timedelta
import json, threading, time
import numpy as np
import pandas as pd
import logging
import requests
from openpyxl import Workbook
from openpyxl.styles import PatternFill
from openpyxl.styles import Font
import os


from main.views import user_require
from S0012 import model


# Create your views here.

programName = 'python'
log_filename = 'python-'+ datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
MEDIA_URL = '/'
#網站入口
@user_require
def main(request):
    if request.method == 'GET':
        
        return render(request,'S0012/main.html')


def produceCode(request):
    ls = model.produceCode(request.POST['en'],request.POST['date'],request.POST['status'],request.POST['radio'])
    return JsonResponse(ls, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

def produceQuery(request):
    logging.info('----produceQuery user------')
    
    if request.POST.get('en') == '':
        return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    en = request.POST['en']
    beh="C10023"
    if en=='N':
        beh="C10119"
    elif en=='F':
        beh="A40567"
    elif en=='G':
        beh="C10021"
     
    
    immud13 = request.POST['date']
    date_object = datetime.strptime(immud13, '%Y-%m-%d') + timedelta(days=1)
    
    list1 = model.getOGB(beh,immud13,date_object.strftime("%Y-%m-%d"))
    #logging.info('-----------------------------produceQuery -------------------------')   
    #logging.info(list1)   
    return JsonResponse(list1, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

  
def enterTT(request):
    if request.POST.get('data') != '[]':
        immud13 = request.POST.get('date', None)
        sqllist = []
        obj = json.loads(request.POST['data'])
        user = str(request.user)
        logging.info('--user:' + str(user)) 
        if user =="jaylee" :
            SQLstring = "insert into ImnFileLotno(Imnud06,imn03,imnud10,imnud05,imn06,imn01,ogb31,ogb32,oga032,imm03,Lotno,imn02,createby,pickdate) values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s) " 
            for row in obj:
                if row['LOTNO'].strip():
                    #OGB31,OGB32,TO_CHAR(IMMUD13,'YYYY/MM/DD')AS IMMUD13,OGA032,IMNUD06,IMN03,IMNUD10,IMNUD05,IMN06,IMA02,IMN01,IMN02,IMM03,IMN04,' ' LOTNO
                    #SQLstring = "insert into ImnFileLotno(Imnud06,imn03,imnud10,imnud05,imn06,imn01,ogb31,ogb32,oga032,imm03,Lotno,imn02,createby,pickdate) values('{0}','{1}',{2},'{3}','{4}','{5}','{6}','{7}','{8}','{9}','{10}','{11}','{12}','{13}')" 
                    ldata = (row['IMNUD06'], row['IMN03'],row['IMNUD10'],row['IMNUD05'],row['IMN06'],row['IMN01'],row['OGB31'],row['OGB32'],row['OGA032'],row['IMM03'],row['LOTNO'],row['IMN02'],user,immud13)
                    sqllist.append(ldata)
                
            logging.info('-----SQL:' +SQLstring)    
            logging.info('---------------sqllist----------------------')
            logging.info(sqllist)
            if sqllist:
                model.up_IMNLotno(SQLstring,sqllist)
        
    return HttpResponse(1)
    
def download(request):
    immud13 = request.POST.get('date', None)
    en = request.POST.get('en', None)
    beh="C10023"
    if en=='N':
        beh="C10119"
    elif en=='F':
        beh="A40567"
    elif en=='G':
        beh="C10021"
        
    
    output_file = generate_excel(beh,immud13)
    #output_file_path = os.path.join('media', excel_file)
    output_file_full_path = os.path.join(MEDIA_ROOT, output_file)
    
    #logging.info('------------------------output_file--------------------')
    #logging.info(output_file_full_path)    
       
    #return send_file(excel_file, as_attachment=True, download_name='output.xlsx', mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    #with open(output_file_full_path, 'rb') as excel_file:
    #    response = HttpResponse(excel_file.read(), content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    #    response['Content-Disposition'] = f'attachment; filename={output_file}'
    #logging.info(response) 
    list1 = {"url": output_file,"status":"200"}
    return JsonResponse(list1, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

def generate_excel(beh,immud13):
    
    output_file = "ogbfile" + datetime.now().strftime("%Y-%m-%d_%H_%M_%S.xlsx") 
    date_object = datetime.strptime(immud13, '%Y-%m-%d') + timedelta(days=1)
    
    list1 = model.getOGB(beh,immud13,date_object.strftime("%Y-%m-%d"))
    workbook = Workbook()
    herder =["訂單","NO","揀貨日","客戶","出貨單","料號","件數","重量Kg","批號","品名","單位","調撥單","SN","倉庫"]
        
    sheet = workbook.active
    if list1 :
        header_row = list(list1[0].keys())
        sheet.append(herder)
    
        
    # Write the list to the sheet
        for item  in list1:
            logging.info(item )
            row_data = [item[key] for key in header_row]
            sheet.append(row_data)
          
        sheet.column_dimensions["A"].width = 18
        sheet.column_dimensions["B"].width = 6
        sheet.column_dimensions["C"].width = 12
        sheet.column_dimensions["D"].width = 20
        sheet.column_dimensions["E"].width = 18
        sheet.column_dimensions["F"].width = 14
        sheet.column_dimensions["G"].width = 10
        sheet.column_dimensions["H"].width = 12
        sheet.column_dimensions["I"].width = 14
        sheet.column_dimensions["J"].width = 32
        sheet.column_dimensions["K"].width = 8
        sheet.column_dimensions["L"].width = 18
        sheet.column_dimensions["N"].width = 12
        font = Font(name='Arial', size=12, bold=False, italic=False, color='000080')
        
        #高度
        for i in range(1, 501):
            sheet.row_dimensions[i].height = 16
        
        fill_gen = PatternFill("solid", start_color="FFFF00")
        
        for row in sheet["A1:P1"]:
            for cell in row:
                cell.fill = fill_gen
                
        sheet.cell(1,550).font = font
        #output_file_path = os.path.join('media', output_file)
        output_file_full_path = 'D:\\ReportWeb\\UploadFile\\'+ output_file
        logging.info('------------------------output_file_full_path--------------------')
        logging.info(output_file_full_path) 
        
        
        workbook.save(output_file_full_path)
        return output_file    
    return ""
    
    
