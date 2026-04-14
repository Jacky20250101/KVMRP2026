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
from M0006 import model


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
        
        return render(request,'M0006/main.html')


def produceCode(request):
    ls = model.produceCode(request.POST['en'],request.POST['date'],request.POST['status'],request.POST['radio'])
    return JsonResponse(ls, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

def produceQuery(request):
    logging.info('----1226produceQuery user------')
    
    #if request.POST.get('en') == '':
    #    return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    en = request.POST.get('en', None)
    
    
    list1 = model.getKGSize(en)
    #logging.info('-----------------------------produceQuery -------------------------')   
    #logging.info(list1)   
    return JsonResponse(list1, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

  
def SaveData(request):
    logging.info('------------SaveData data-----------------------------------') 
     #model.py, DB Comector.py 需要更新
    if request.POST.get('data') != '[]':
        immud13 = request.POST.get('date', None)
        en = request.POST['en']
        sqllist = []
        obj = json.loads(request.POST['data'])
        sql_string=""
        sqllist=list()
        for row in obj:
            sql_string = """update wt.dbo.Kgsize set [Kg-155] = '{0}',[Kg-160] = '{1}',[Kg-165] = '{2}',[Kg-170] = '{3}',[Kg-175] = '{4}',[Kg-180] = '{5}',[Kg-185] = '{6}',
                    [Kg-190] = '{7}',[Kg-195] = '{8}',[Kg-200] = '{9}',[Kg-205] = '{10}',[Kg-210] = '{11}',[Kg-215] = '{12}',[Kg-220] = '{13}',
                        [Kg-225] = '{14}',[Kg-230] = '{15}',[Kg-235] = '{16}',[Kg-240] = '{17}',
                    [Kg-245] = '{18}' WHERE wType = '{19}' and behno='{20}' """.format(row['Kg-155'],row['Kg-160'],row['Kg-165'],row['Kg-170'],row['Kg-175'],row['Kg-180']
                ,row['Kg-185'],row['Kg-190'],row['Kg-195'],row['Kg-200'],row['Kg-205']
                ,row['Kg-210'],row['Kg-215'],row['Kg-220'],row['Kg-225'],row['Kg-230']
                ,row['Kg-235'],row['Kg-240'],row['Kg-245'],row['wType'],en)
            #sqllist.append(sql_string)
            ldata = (row['Kg-155'],row['Kg-160'],row['Kg-165'],row['Kg-170'],row['Kg-175'],row['Kg-180'],row['Kg-185'],row['Kg-190'],row['Kg-195'],row['Kg-200'],row['Kg-205'],row['Kg-210'],row['Kg-215'],row['Kg-220'],row['Kg-225'],row['Kg-230'],row['Kg-235'],row['Kg-240'],row['Kg-245'],row['wType'],en)
            sqllist.append(ldata)
    sql_template = "UPDATE wt.dbo.Kgsize SET [Kg-155] = ?, [Kg-160] = ?, [Kg-165] = ?, [Kg-170] = ?, [Kg-175] = ?, [Kg-180] = ?, [Kg-185] = ?, [Kg-190] = ?, [Kg-195] = ?, [Kg-200] = ?, [Kg-205] = ?, [Kg-210] = ?, [Kg-215] = ?, [Kg-220] = ?, [Kg-225] = ?, [Kg-230] = ?, [Kg-235] = ?, [Kg-240] = ?, [Kg-245] = ? WHERE wType = ? and behno=? "
    
    list1 = model.up_KGSize(sql_template,sqllist)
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
    
    
