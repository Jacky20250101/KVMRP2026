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
from M0008 import model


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
        
        return render(request,'M0008/main.html')


def produceCode(request):
    ls = model.produceCode(request.POST['en'],request.POST['date'],request.POST['status'],request.POST['radio'])
    return JsonResponse(ls, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

def produceQuery(request):
    en = request.POST.get('en', None)
    logging.info('----M0007 produceQuery -----' + en)
    
    #if request.POST.get('en') == '':
    #    return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    
    list1 = model.getKGSize(en)
    #logging.info('-----------------------------produceQuery -------------------------')   
    #logging.info(list1)   
    return JsonResponse(list1, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

  
def SaveData(request):
    logging.info('------------SaveData data-----------------------------------') 
     
    if request.POST.get('data') != '[]':
        prdate = request.POST.get('date', None)
        cardata = request.POST.get('cardata', None)
        
        
        en = request.POST.get('en', None)
        Cerf = request.POST.get('Cerf', None)
        sqllist = []
        obj = json.loads(request.POST['data'])
        logging.info(obj)
        sql_string=""
        sqllist=list()
        resp = model.getOutput(prdate,en,Cerf)
        sql_template=""
        car_template=""
        carlist=list()
        #exists data use Updated   row['Kg-155'],row['Kg-160'],
        for row in obj:
                ldata = (row['Kg-165'],row['Kg-170'],row['Kg-175'],row['Kg-180'],row['Kg-185'],row['Kg-190'],row['Kg-195'],row['Kg-200'],row['Kg-205'],row['Kg-210'],row['Kg-215'],row['Kg-220'],row['Kg-225'],row['Kg-230'],row['Kg-235'],row['Kg-240'],row['WetSum'],prdate,Cerf,en,row['wType'])
                sqllist.append(ldata)
        #[Kg-155],[Kg-160],   [Kg-155]=?,[Kg-160]=?,  cars['Kg155'],cars['Kg160'],
        #model.py, DB Comector.py 需要更新
        if resp :
            
            sql_template = """update wt.dbo.ProdOutput set [Kg-165]=?,[Kg-170]=?,[Kg-175]=?,[Kg-180]=?,[Kg-185]=?,[Kg-190]=?,[Kg-195]=?,[Kg-200]=?,[Kg-205]=?,[Kg-210]=?,[Kg-215]=?,[Kg-220]=?,[Kg-225]=?,[Kg-230]=?,[Kg-235]=?,[Kg-240]=?,WetSum=?
            where [PRDate]=? and [Cerf]=? and [Behno]=? and [wType]=?
            """
        else :
            sql_template = """Insert wt.dbo.ProdOutput([Kg-165],[Kg-170],[Kg-175],[Kg-180],[Kg-185],[Kg-190],[Kg-195],[Kg-200],[Kg-205],[Kg-210],[Kg-215],[Kg-220],[Kg-225],[Kg-230],[Kg-235],[Kg-240],WetSum,[PRDate],[Cerf],[Behno],[wType]) 
            values(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
            """
        list1 = model.up_KGSize(sql_template,sqllist)
        if cardata:
            cars = json.loads(cardata)
            resp = model.getCar(prdate,en,Cerf)
            
            ldata = (cars['Kg165'],cars['Kg170'],cars['Kg175'],cars['Kg180'],cars['Kg185'],cars['Kg190'],cars['Kg195'],cars['Kg200'],cars['Kg205'],cars['Kg210'],cars['Kg215'],cars['Kg220'],cars['Kg225'],cars['Kg230'],cars['Kg235'],cars['Kg240'],prdate,Cerf,en)
            carlist.append(ldata)
            
            if resp :
                sql_template = """update wt.dbo.carinput set [Kg-165]=?,[Kg-170]=?,[Kg-175]=?,[Kg-180]=?,[Kg-185]=?,[Kg-190]=?,[Kg-195]=?,[Kg-200]=?,[Kg-205]=?,[Kg-210]=?,[Kg-215]=?,[Kg-220]=?,[Kg-225]=?,[Kg-230]=?,[Kg-235]=?,[Kg-240]=?
                where [PRDate]=? and [Cerf]=? and [Behno]=? 
                """
            else:
                sql_template = """Insert wt.dbo.carinput([Kg-165],[Kg-170],[Kg-175],[Kg-180],[Kg-185],[Kg-190],[Kg-195],[Kg-200],[Kg-205],[Kg-210],[Kg-215],[Kg-220],[Kg-225],[Kg-230],[Kg-235],[Kg-240],[PRDate],[Cerf],[Behno]) 
                values(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
                """
            #logging.info(sql_template)
            #logging.info(carlist)
            list1 = model.up_KGSize(sql_template,carlist)
    return HttpResponse(1)
    
def download(request):
    if request.POST.get('data') != '[]':
        obj = json.loads(request.POST['data'])
        output_file = generate_excel(obj)
        list1 = {"url": output_file,"status":"200"}
        return JsonResponse(list1, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    else:
        return HttpResponse(0)

        
    
    
    #output_file_path = os.path.join('media', excel_file)
    #output_file_full_path = os.path.join(MEDIA_ROOT, output_file)
    
    #logging.info('------------------------output_file--------------------')
    #logging.info(output_file_full_path)    
       
    #return send_file(excel_file, as_attachment=True, download_name='output.xlsx', mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    #with open(output_file_full_path, 'rb') as excel_file:
    #    response = HttpResponse(excel_file.read(), content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    #    response['Content-Disposition'] = f'attachment; filename={output_file}'
    #logging.info(response) 
    

def generate_excel(beh,immud13):
    
    output_file = "ProdOutput" + datetime.now().strftime("%Y-%m-%d_%H_%M_%S.xlsx") 
    date_object = datetime.strptime(immud13, '%Y-%m-%d') + timedelta(days=1)
    
    list1 = model.getOGB(beh,immud13,date_object.strftime("%Y-%m-%d"))
    workbook = Workbook()
    herder =["類別","1.65Kg","1.70Kg","1.75Kg","1.80Kg","1.85Kg","1.90Kg","1.95Kg","2.00Kg","2.05Kg","2.10Kg","2.15Kg","2.20Kg","2.25Kg","2.30Kg","2.35Kg","2.40Kg","SN"]
        
    sheet = workbook.active
    if list1 :
        header_row = list(list1[0].keys())
        sheet.append(herder)
    
        
    # Write the list to the sheet
        for item  in list1:
            row_data = [item[key] for key in header_row]
            sheet.append(row_data)
          
        sheet.column_dimensions["A"].width = 14
        sheet.column_dimensions["B"].width = 8
        sheet.column_dimensions["C"].width = 8
        sheet.column_dimensions["D"].width = 8
        sheet.column_dimensions["E"].width = 8
        sheet.column_dimensions["F"].width = 8
        sheet.column_dimensions["G"].width = 8
        sheet.column_dimensions["H"].width = 8
        sheet.column_dimensions["I"].width = 8
        sheet.column_dimensions["J"].width = 8
        sheet.column_dimensions["K"].width = 8
        sheet.column_dimensions["L"].width = 8
        sheet.column_dimensions["M"].width = 8
        sheet.column_dimensions["N"].width = 8
        sheet.column_dimensions["O"].width = 8
        sheet.column_dimensions["P"].width = 8
        sheet.column_dimensions["Q"].width = 8
        sheet.column_dimensions["R"].width = 8
        
        font = Font(name='Arial', size=12, bold=False, italic=False, color='000080')
        
        #高度
        for i in range(1, 201):
            sheet.row_dimensions[i].height = 14
        
        fill_gen = PatternFill("solid", start_color="FFFF00")
        
        for row in sheet["A1:R1"]:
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
    
    
