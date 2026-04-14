from django.shortcuts import render,HttpResponse
from django.http import JsonResponse
import json,threading
import time, datetime
from main.views import user_require
from I0008 import model
from model import KR_SMfactor
import logging
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import PatternFill
from openpyxl.styles import Font
from openpyxl.styles import NamedStyle, Alignment

# Create your views here.
programName = 'I0008'
log_filename = 'I0008-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\Test\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')
                        
#網站入口
@user_require
def main(request):
    if request.method == 'GET':
        return render(request,'I0008.html')


def StockQuery(request):
    logging.info('-----------------StockQuery---------------')
    if request.POST['en'] == '':
        return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    oga41=""
    beh_no = request.POST['en']
    oga41 = "'"+beh_no+"'"
    if (beh_no == "N" or beh_no == "I"):
        oga41 = "'N','I'"
    
    showinfo = model.StockQuery(oga41,request.POST['sdate'],request.POST['edate'])

    pn =""
    logging.info(showinfo)
    df = pd.DataFrame(showinfo)
    logging.info(df)
    grouped = df.groupby('PN', sort=True)
    showlist = list()
    # Group by PN 並計算 PWET 和 PICS 總和，再依 PN 排序
    ct =0
    for pn, group in grouped:
        data = df[df['PN'] == pn]
        logging.info(data)
        for index, row in data.iterrows():
            if(ct==0):
               ldata={'PN':row['PN'],'PR_NAME':row['PR_NAME'],'LOTNO':row['LOTNO'],'PR_SIZE':row['PR_SIZE'],'PWET':row['PWET'],'PICS':row['PICS'],'SM_DATE':row['SM_DATE']}
            else:
               ldata={'PN':row['PN'],'PR_NAME':'','LOTNO':row['LOTNO'],'PR_SIZE':row['PR_SIZE'],'PWET':row['PWET'],'PICS':row['PICS'],'SM_DATE':row['SM_DATE']}
            if ldata:
                showlist.append(ldata)
            ct +=1
        ct=0    
    logging.info(showlist)            
    
    return JsonResponse(showlist, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    
def download(request):
    if request.POST['en'] == '':
        return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    oga41=""
    fname="ProdStock"
    beh_no = request.POST['en']
    oga41 = "'"+beh_no+"'"
    if (beh_no == "N" or beh_no == "I"):
        oga41 = "'N','I'"
    
    showinfo = model.StockQuery(oga41,request.POST['sdate'],request.POST['edate'])

    pn =""
    logging.info(showinfo)
    df = pd.DataFrame(showinfo)
    logging.info(df)
    grouped = df.groupby('PN', sort=True)
    showlist = list()
    # Group by PN 並計算 PWET 和 PICS 總和，再依 PN 排序
    ct =0
    for pn, group in grouped:
        data = df[df['PN'] == pn]
        logging.info(data)
        for index, row in data.iterrows():
            if(ct==0):
               ldata={'PN':row['PN'],'PR_NAME':row['PR_NAME'],'SM_DATE':row['SM_DATE'],'PR_SIZE':row['PR_SIZE'],'LOTNO':row['LOTNO'],'PICS':row['PICS'],'PWET':row['PWET']}
            else:
               ldata={'PN':row['PN'],'PR_NAME':'','SM_DATE':row['SM_DATE'],'PR_SIZE':row['PR_SIZE'],'LOTNO':row['LOTNO'],'PICS':row['PICS'],'PWET':row['PWET']}
            if ldata:
                showlist.append(ldata)
            ct +=1
        ct=0    

    
    if (showlist):
    
        output_file = generate_excel(showlist,fname)
        list1 = {"url": output_file,"status":"200"}
    else:
        list1 = {"url": "","status":"200"}
    return JsonResponse(list1, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

def generate_excel(datalist,fname):
    
    output_file = fname + datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.xlsx") 
    #date_object = datetime.datetime.strptime(immud13, '%Y-%m-%d') + timedelta(days=1)
    
    workbook = Workbook()
    herder =["料號","品名","生產日","單位","批號","件數","重量"]
        
    sheet = workbook.active
    if datalist :
        header_row = list(datalist[0].keys())
        sheet.append(herder)
    
        
    # Write the list to the sheet
        for item  in datalist:
            row_data = [item[key] for key in header_row]
            sheet.append(row_data)
          
        sheet.column_dimensions["A"].width = 12
        sheet.column_dimensions["B"].width = 36
        sheet.column_dimensions["C"].width = 14
        sheet.column_dimensions["D"].width = 9
        sheet.column_dimensions["E"].width = 16
        sheet.column_dimensions["F"].width = 12
        sheet.column_dimensions["G"].width = 12
        
                        
        #Header高度
        sheet.row_dimensions[1].height = 22
        font = Font(bold=True, size=14)
        for cell in sheet[1]:
            cell.font = font
            
        #for cell in sheet["C"]:
        #    cell.number_format = "@"
            
    
        #head Color
        fill_gen = PatternFill("solid", start_color="FFFF00")
        for row in sheet["A1:G1"]:
            for cell in row:
                cell.fill = fill_gen
        #detail 高度
        for i in range(2, 3601):
            sheet.row_dimensions[i].height = 22
        
        font = Font(name='Arial', size=14, bold=False, italic=False, color='000080')                
        sheet.cell(2,900).font = font
        #output_file_path = os.path.join('media', output_file)
        output_file_full_path = 'D:\\ReportWeb\\UploadFile\\'+ output_file
        logging.info('------------------------output_file_full_path--------------------')
        logging.info(output_file_full_path) 
        
        
        workbook.save(output_file_full_path)
        return output_file    
    return ""
    