from django.shortcuts import render,HttpResponse
from django.http import JsonResponse
import json,threading

from main.views import user_require
from B0007 import model
from datetime import datetime
import logging
from openpyxl import Workbook
from openpyxl.styles import PatternFill
from openpyxl.styles import Font
from openpyxl.styles import NamedStyle, Alignment


# Create your views here.


programName = 'B0007'
log_filename = 'B0007-'+ datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\Test\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')
                        
#網站入口
@user_require
def main(request):
    if request.method == 'GET':
        return render(request,'B0007/main.html')


def produceCode(request):
    logging.info('---produceCode-------')
    date = request.POST['date']
    if date == None or date=="":
        return JsonResponse(list(), safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
        
    mdate = getminguo(date)
    ls = model.produceCode(mdate)
    logging.info(ls)

    if ls:
        fwet = sum(d['FARMWET'] for d in ls)
        fqty = sum(d['FARMQTY'] for d in ls)
        pwet = sum(d['PRDWET'] for d in ls)
        pqty = sum(d['PRDQTY'] for d in ls)
        dwet = sum(d['DEADWET'] for d in ls)
        dqty = sum(d['DEADQTY'] for d in ls)
        #ldata = {"FACDATE":"","WHNO":"","SLAUNO":"","TRUCKNO":"","STR_PRDTIME":"","END_PRDTIME":"","FARMWET":fwet,"FARMQTY":fqty,pqty:"","PRDWET":pwet,"AVGWET":0,"DEADQTY":dqty,"DEADWET":dwet,"SCALENO":"","CUSNO":"","CUSNA1":"","PRE_AVGWET":0,"QC_D1QTY":0,"QC_D1WET":0,"WORKORDER"：""}
        ldata ={'FACDATE': '', 'WHNO': '', 'SLAUNO': '', 'TRUCKNO': '合計:', 'STR_PRDTIME': '', 'END_PRDTIME': '', 'FARMWET': fwet, 'FARMQTY': fqty, 'PRDQTY': pqty, 'PRDWET': pwet, 'AVGWET': 0, 'DEADQTY': dqty, 'DEADWET': dwet, 'SCALENO': '', 'CUSNO': '', 'CUSNA1': '', 'PRE_AVGWET': 0, 'QC_D1QTY': 0, 'QC_D1WET': 0, 'WORKORDER': ''}
        
        ls.append(ldata)

        
    return JsonResponse(ls, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

def getminguo(prdate: str) -> str:
    # Parse the input date string to a datetime object
    date_object = datetime.strptime(prdate, "%Y-%m-%d")
    
    # Calculate the Minguo year by subtracting 1911
    minguo_year = date_object.year - 1911
    
    # Format the Minguo date as "YYYMMDD"
    minguo_date = f"{minguo_year:03d}{date_object.month:02d}{date_object.day:02d}"
    
    return minguo_date
def Saveit(request):
    pickdata = json.loads(request.POST['data'])
    lis = str()
    for pick in pickdata:
        logging.info (pick['TRUCKNO'] + " " +pick['WORKORDER'] )
        lis += "'" + pick['TRUCKNO'] + "'" + "," +pick['WORKORDER']
        
    return HttpResponse(1)    

def download(request):
    logging.info('---download-------')
    date = request.POST['date']
    if date == None:
        return JsonResponse(list(), safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    mdate = getminguo(date)
    picklist = model.produceCode(mdate)
    if picklist:
        fwet = sum(d['FARMWET'] for d in picklist)
        fqty = sum(d['FARMQTY'] for d in picklist)
        pwet = sum(d['PRDWET'] for d in picklist)
        pqty = sum(d['PRDQTY'] for d in picklist)
        dwet = sum(d['DEADWET'] for d in picklist)
        dqty = sum(d['DEADQTY'] for d in picklist)
        #ldata = {"FACDATE":"","WHNO":"","SLAUNO":"","TRUCKNO":"","STR_PRDTIME":"","END_PRDTIME":"","FARMWET":fwet,"FARMQTY":fqty,pqty:"","PRDWET":pwet,"AVGWET":0,"DEADQTY":dqty,"DEADWET":dwet,"SCALENO":"","CUSNO":"","CUSNA1":"","PRE_AVGWET":0,"QC_D1QTY":0,"QC_D1WET":0,"WORKORDER"：""}
        ldata ={'FACDATE': '', 'WHNO': '', 'SLAUNO': '', 'TRUCKNO': '合計:', 'STR_PRDTIME': '', 'END_PRDTIME': '', 'FARMWET': fwet, 'FARMQTY': fqty, 'PRDQTY': pqty, 'PRDWET': pwet, 'AVGWET': 0, 'DEADQTY': dqty, 'DEADWET': dwet, 'SCALENO': '', 'CUSNO': '', 'CUSNA1': '', 'PRE_AVGWET': 0, 'QC_D1QTY': 0, 'QC_D1WET': 0}
        picklist.append(ldata)
    
    columns = ['SLAUNO','TRUCKNO','STR_PRDTIME','END_PRDTIME','FARMWET','FARMQTY','PRDQTY','PRDWET','DEADQTY','DEADWET','AVGWET','PRE_AVGWET']

    # 過濾字典中的指定鍵
    newlist = [{key: d[key] for key in columns} for d in picklist]
    
    if (newlist):
        output_file = generate_excel(newlist,mdate)
        list1 = {"url": output_file,"status":"200"}
    else:
        list1 = {"url": "","status":"200"}
    return JsonResponse(list1, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

def generate_excel(datalist,fdate):
    
    output_file = "FSChicken" + fdate + datetime.now().strftime("_%H_%M_%S.xlsx") 
    #date_object = datetime.datetime.strptime(immud13, '%Y-%m-%d') + timedelta(days=1)
    
    workbook = Workbook()
    herder =["序號","車牌","開始","結束","農場磅重","農場羽","屠宰羽","屠宰重","死雞羽","死雞重","平均重","農場均重"]
        
    sheet = workbook.active
    if datalist :
        header_row = list(datalist[0].keys())
        sheet.append(herder)
    
        
    # Write the list to the sheet
        for item  in datalist:
            row_data = [item[key] for key in header_row]
            sheet.append(row_data)
          
        sheet.column_dimensions["A"].width = 8
        sheet.column_dimensions["B"].width = 14
        sheet.column_dimensions["C"].width = 10
        sheet.column_dimensions["D"].width = 10
        sheet.column_dimensions["E"].width = 14
        sheet.column_dimensions["F"].width = 14
        sheet.column_dimensions["G"].width = 14
        sheet.column_dimensions["H"].width = 14
        sheet.column_dimensions["I"].width = 14
        sheet.column_dimensions["J"].width = 14
        sheet.column_dimensions["K"].width = 14
        sheet.column_dimensions["L"].width = 14
        #sheet.column_dimensions["M"].width = 20
        
        
        
       # sheet.column_dimensions["H"].width = 18
        
                
        #Header高度
        sheet.row_dimensions[1].height = 22
        font = Font(bold=True, size=14)
        for cell in sheet[1]:
            cell.font = font
            
    
        #head Color
        fill_gen = PatternFill("solid", start_color="FFFF00")
        for row in sheet["A1:L1"]:
            for cell in row:
                cell.fill = fill_gen
        #detail 高度
        for i in range(2, 1000):
            sheet.row_dimensions[i].height = 22
        
        font = Font(name='Arial', size=14, bold=False, italic=False, color='000080')                
        sheet.cell(2,900).font = font
        #output_file_path = os.path.join('media', output_file)
        output_file_full_path = 'D:\\WebReport\\UploadFile\\'+ output_file
        logging.info('------------------------output_file_full_path--------------------')
        logging.info(output_file_full_path) 
        
        
        workbook.save(output_file_full_path)
        return output_file    
    return ""