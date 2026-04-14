from django.shortcuts import render,HttpResponse
from django.http import JsonResponse
import json,threading
import time, datetime
from main.views import user_require
from S0016 import model
from model import KR_SMfactor
import logging
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import PatternFill
from openpyxl.styles import Font
from openpyxl.styles import NamedStyle, Alignment

# Create your views here.
programName = 'S0016'
log_filename = 'S0016-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\Test\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')
userlist =["ellenho","jaylee","ting","evalin","chenho","sengpeng"]
#網站入口
@user_require
def main(request):
    if request.method == 'GET':
        user = request.user
        logging.info(user)
        if str(user) in userlist:
            logging.info('S0016')
            return render(request,'S0016.html')
        else:
            logging.info('Denid')
            return render(request,'Denied.html')


def QuoteData(request):
    logging.info('----------QuoteData--------')
    if request.POST.get('date') != '[]':
        prdate = request.POST.get('date', '')
        oeb04 = request.POST.get('oeb04', '')
        en = request.POST.get('en', '')
        if en=='2':
            list1 = model.PriceData(prdate,oeb04)
        else:
            list1 = model.QuoteData(prdate,oeb04)
        
        totOEBUD10 = sum(d['OEBUD10'] for d in list1)
        totOEB912 = sum(d['OEB912'] for d in list1)
        ldata = {'OEA01':'','OEB03':'','OEA02':'','OCC02':'','TA_OCC017':'','OEB04':'','IMA02':'','OEB05':'','OEBUD10':totOEBUD10,'OEB912':totOEB912,'OEB13':'','OEB24':'','OEB23':'','OEBUD13':'','OEB16':'','OEB15':'','OAC02':'','OEBUD04':'','CGEN02':'','OEBUD01':'','TA_OEB12':''}
        list1.append(ldata)

    return JsonResponse(list1, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    
def PriceData(request):
    logging.info('----------PriceData--------')
    if request.POST.get('date') != '[]':
        prdate = request.POST.get('date', '')
        oeb04 = request.POST.get('oeb04', '')
        list1 = model.PriceData(prdate,oeb04)
        

    return JsonResponse(list1, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    
def download(request):
    logging.info('----------download--------')
    if request.POST['en'] == '':
        return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    
    en = request.POST['en']
    prdate = request.POST.get('date', '')
    oeb04 = request.POST.get('oeb04', '')
    logging.info(en)
    logging.info(prdate)
    fname="QuoteFile"
    if en=="2" :
        picklist = model.PriceData(prdate,oeb04)
        fname="PriceFile"
    else:
        picklist = model.QuoteData(prdate,oeb04)

    columns = ['OEA01','OEB03','OEA02','OCC02','TA_OCC017','OEB04','IMA02','OEB05','OEBUD10','OEB912','OEB13','OEB24','OEB23','OEBUD13','OEB16','OEB15','OAC02','OEBUD04','CGEN02','OEBUD01','TA_OEB12']

    # 過濾字典中的指定鍵
    newlist = [{key: d[key] for key in columns} for d in picklist]
    
    if (newlist):
        totOEBUD10 = sum(d['OEBUD10'] for d in newlist)
        totOEB912 = sum(d['OEB912'] for d in newlist)
        ldata = {'OEA01':'','OEB03':'','OEA02':'','OCC02':'','TA_OCC017':'','OEB04':'','IMA02':'','OEB05':'','OEBUD10':totOEBUD10,'OEB912':totOEB912,'OEB13':'','OEB24':'','OEB23':'','OEBUD13':'','OEB16':'','OEB15':'','OAC02':'','OEBUD04':'','CGEN02':'','OEBUD01':'','TA_OEB12':''}
        newlist.append(ldata)
    
        output_file = generate_excel(newlist,fname)
        list1 = {"url": output_file,"status":"200"}
    else:
        list1 = {"url": "","status":"200"}
    return JsonResponse(list1, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

def generate_excel(datalist,fname):
    
    output_file = fname + datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.xlsx") 
    #date_object = datetime.datetime.strptime(immud13, '%Y-%m-%d') + timedelta(days=1)
    
    workbook = Workbook()
    herder =["訂單","項次","日期","送貨客戶","配貨順位","料號","品名","單位","訂單件數","訂單數量","單價","已出貨","未出貨","生產日","調撥日","出貨日","生產地","生產備註","建立者","訂單備註","核準特賣日"]
        
    sheet = workbook.active
    if datalist :
        header_row = list(datalist[0].keys())
        sheet.append(herder)
    
        
    # Write the list to the sheet
        for item  in datalist:
            row_data = [item[key] for key in header_row]
            sheet.append(row_data)
          
        sheet.column_dimensions["A"].width = 17
        sheet.column_dimensions["B"].width = 6
        sheet.column_dimensions["C"].width = 10
        sheet.column_dimensions["D"].width = 14
        sheet.column_dimensions["E"].width = 6
        sheet.column_dimensions["F"].width = 14
        sheet.column_dimensions["G"].width = 20
        sheet.column_dimensions["H"].width = 4
        sheet.column_dimensions["I"].width = 10
        sheet.column_dimensions["J"].width = 10
        sheet.column_dimensions["K"].width = 10
        sheet.column_dimensions["L"].width = 10
        sheet.column_dimensions["M"].width = 10
        sheet.column_dimensions["N"].width = 12
        sheet.column_dimensions["O"].width = 12
        sheet.column_dimensions["P"].width = 12
        sheet.column_dimensions["Q"].width = 11
        sheet.column_dimensions["R"].width = 12
        sheet.column_dimensions["S"].width = 12
        sheet.column_dimensions["T"].width = 12
        sheet.column_dimensions["U"].width = 11
        
        
       # sheet.column_dimensions["H"].width = 18
        
                
        #Header高度
        sheet.row_dimensions[1].height = 22
        font = Font(bold=True, size=14)
        for cell in sheet[1]:
            cell.font = font
            
    
        #head Color
        fill_gen = PatternFill("solid", start_color="FFFF00")
        for row in sheet["A1:U1"]:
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
    