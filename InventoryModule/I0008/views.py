from django.shortcuts import render,HttpResponse
from django.http import JsonResponse
import json,threading
import time, datetime
from datetime import timedelta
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
    pn = request.POST.get('pn', None)
    
    showlist = getStockF(beh_no,request.POST['sdate'],request.POST['edate'],pn)
    """
    IMG05="KV"
    
    oga41 = "'"+beh_no+"'"
    if (beh_no == "N" or beh_no == "I"):
        oga41 = "'N','I'"
        IMG05="KB"
    elif (beh_no == "Y" ):
        IMG05="KY"
    elif (beh_no == "G" ):
        IMG05="KC"
    showinfo = model.StockQuery(oga41,request.POST['sdate'],request.POST['edate'],pn)
    logging.info(showinfo)
    TTstock = model.TTStockQ(IMG05)
    logging.info(TTstock)
    for stock in showinfo:
        for t in TTstock:
            if stock['PN'] == t['IMG01'] and stock['LOTNO'] == t['IMG04']:
                stock['IMG10'] = t['IMG10']
                break  # 找到匹配後跳出內層迴圈
    pn =""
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
               ldata={'PN':row['PN'],'PR_NAME':row['PR_NAME'],'FS':row['FS'],'LOTNO':row['LOTNO'],'PR_SIZE':row['PR_SIZE'],'PWET':row['PWET'],'PICS':row['PICS'],'SM_DATE':row['SM_DATE'],'NWET':row['NWET'],'IMG10':row['IMG10']}
            else:
               ldata={'PN':row['PN'],'PR_NAME':'','FS':row['FS'],'LOTNO':row['LOTNO'],'PR_SIZE':row['PR_SIZE'],'PWET':row['PWET'],'PICS':row['PICS'],'SM_DATE':row['SM_DATE'],'NWET':row['NWET'],'IMG10':row['IMG10']}
            if ldata:
                showlist.append(ldata)
            ct +=1
        ct=0    
    logging.info(showlist)            
    """
    return JsonResponse(showlist, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

def TTStock(request):
    logging.info('-----------------TTStock---------------')
    PN = request.POST.get('PN', None)
    if PN == None or PN == '':
        return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
   
    LOTNO = request.POST['LOTNO']
                        
    showinfo = model.TTStock(PN,LOTNO)
          
    
    return JsonResponse(showinfo, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    
    
def SixQuery(request):
    logging.info('-----------------FrozenQuery---------------')
    if request.POST['en'] == '':
        return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    oga41=""
    beh_no = request.POST['en']
    oga41 = "'"+beh_no+"'"
    if (beh_no == "N" or beh_no == "I"):
        oga41 = "'N','I'"
    
    showinfo = model.SixQuery(oga41,request.POST['sdate'],request.POST['edate'])
    return JsonResponse(showinfo, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    
def FrozenQuery(request):
    logging.info('-----------------FrozenQuery---------------')
    if request.POST['en'] == '':
        return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    oga41=""
    beh_no = request.POST['en']
    pn = request.POST['pn']
    showlist = QueryFrozen(beh_no,oga41,request.POST['sdate'],request.POST['edate'],"",pn,"")  
        
    
    return JsonResponse(showlist, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    
def NoneFrozenQuery(request):
    logging.info('-----------------FrozenQuery---------------')
    if request.POST['en'] == '':
        return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    oga41=""
    beh_no = request.POST['en']
    pn = request.POST.get('pn', None)
    
    
    prdate = (datetime.datetime.now() - timedelta(days=2)).strftime("%Y-%m-%d")
    showlist = QueryFrozen(beh_no,oga41,request.POST['sdate'],request.POST['edate'],prdate,pn,"")
        
    return JsonResponse(showlist, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    
def download(request):
    if request.POST['stype'] == '':
        return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    oga41=""
    
    beh_no = request.POST['en']
    
    pn = request.POST.get('pn', None)
    #stype
    stype = request.POST['stype']
    
    oga41 = "'"+beh_no+"'"
    if (beh_no == "N" or beh_no == "I"):
        oga41 = "'N','I'"
    fname=""
    showlist = list()
    herder =["料號","品名","氣水冷","生產日","單位","批號","件數","重量","TT庫存"]
    if stype=="1":
        #showinfo = model.StockQuery(oga41,request.POST['sdate'],request.POST['edate'],pn)
        showlist = getStockF(beh_no,request.POST['sdate'],request.POST['edate'],pn)
        
        fname="ProdStock"
        """
        df = pd.DataFrame(showinfo)
        grouped = df.groupby('PN', sort=True)
        ct =0
        for pn, group in grouped:
            data = df[df['PN'] == pn]
            logging.info(data)
            for index, row in data.iterrows():
                if(ct==0):
                   ldata={'PN':row['PN'],'PR_NAME':row['PR_NAME'],'FS':row['FS'],'SM_DATE':row['SM_DATE'],'PR_SIZE':row['PR_SIZE'],'LOTNO':row['LOTNO'],'PICS':row['PICS'],'PWET':row['PWET'],'NWET':row['NWET']}
                else:
                   ldata={'PN':row['PN'],'PR_NAME':'','FS':row['FS'],'SM_DATE':row['SM_DATE'],'PR_SIZE':row['PR_SIZE'],'LOTNO':row['LOTNO'],'PICS':row['PICS'],'PWET':row['PWET'],'NWET':row['NWET']}
                if ldata:
                    showlist.append(ldata)
                ct +=1
            ct=0
        """
    elif stype=="2":
        herder =["工單","料號","品名","生產日","單位","批號","件數","重量"]
        showlist = model.SixQuery(oga41,request.POST['sdate'],request.POST['edate'])
        fname="SixProdStock"
    elif stype=="3":
        herder =["料號","品名","氣水冷","生產日","單位","批號","件數","重量","TT庫存"]
        #showlist = model.FrozenExcel(oga41,request.POST['sdate'],request.POST['edate'],"",pn)
        showlist = QueryFrozen(beh_no,oga41,request.POST['sdate'],request.POST['edate'],"",pn,"1") 
        fname="FrozenProdStock"
    elif stype=="4":
        herder =["料號","品名","氣水冷","生產日","單位","批號","件數","重量","TT庫存"]
        prdate = (datetime.datetime.now() - timedelta(days=2)).strftime("%Y-%m-%d")
        #showlist = model.FrozenExcel(oga41,request.POST['sdate'],request.POST['edate'],prdate,pn)
        showlist = QueryFrozen(beh_no,oga41,request.POST['sdate'],request.POST['edate'],prdate,pn,"1") 
        fname="NoneFrozenProdStock"
    pn =""
    
    if (showlist):
        output_file = generate_excel(showlist,fname,herder)
        list1 = {"url": output_file,"status":"200"}
    else:
        list1 = {"url": "","status":"200"}
    return JsonResponse(list1, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

def QueryFrozen(beh_no,oga41,sdate,edate,prdate,pn,qtype):
    oga41 = "'"+beh_no+"'"
    IMG05="KV"
    if (beh_no == "N" or beh_no == "I"):
        oga41 = "'N','I'"
        IMG05="KB"
    elif (beh_no == "Y" ):
        IMG05="KY"
    elif (beh_no == "G" ):
        IMG05="KC"
    showinfo = model.FrozenQuery(oga41,sdate,edate,prdate,pn,qtype)
    TTstock = model.TTStockQ(IMG05)
    
    logging.info(TTstock)
    
    for stock in showinfo:
        for t in TTstock:
            if stock['PN'] == t['IMG01'] and stock['LOTNO'] == t['IMG04']:
                stock['IMG10'] = t['IMG10']
                break  # 找到匹配後跳出內層迴圈
    pwet=0
    nwet=0
    img10=0
    pnum=""
    today = datetime.datetime.today()

    # 取得最近兩天的日期（包括今天和昨天）
    dates = [(today - timedelta(days=i)).strftime('%Y-%m-%d') for i in range(2)]
    pname=""
    
    df = pd.DataFrame(showinfo)
    logging.info(df)
    grouped = df.groupby('PN', sort=True)
    showlist = list()
    # Group by PN 並計算 PWET 和 PICS 總和，再依 PN 排序
    ct =0
    for pname, group in grouped:
        data = df[df['PN'] == pname]
        logging.info(data)
        for index, row in data.iterrows():
            if( row['SM_DATE'] in dates):
               pname = "<font color='red' size='4'><b>"+ row['PR_NAME']+'</b></font>'
            else:
                pname = row['PR_NAME']
            ldata={'PN':row['PN'],'PR_NAME': pname,'FS':row['FS'],'LOTNO':row['LOTNO'],'PR_SIZE':row['PR_SIZE'],'PWET':row['PWET'],'NWET':row['NWET'],'PICS':row['PICS'],'SM_DATE':row['SM_DATE'],'IMG10':row['IMG10']}
            showlist.append(ldata)
            
            ct +=1
            pwet += float(row['PWET'])
            nwet += float(row['NWET'])
            img10 += float(row['IMG10'])
        if pn:
            showlist.append({'PN':pnum,'PR_NAME':'合計','FS':'','SM_DATE':'','LOTNO':'','PICS':'','PWET': round(pwet,2) ,'NWET': round(nwet,2),'IMG10': round(img10,2),'PR_SIZE':''})
        ct=0
    return showlist
    
def getStockF(beh_no,sdate,edate,pn):

    IMG05="KV"
    oga41 = "'"+beh_no+"'"
    if (beh_no == "N" or beh_no == "I"):
        oga41 = "'N','I'"
        IMG05="KB"
    elif (beh_no == "Y" ):
        IMG05="KY"
    elif (beh_no == "G" ):
        IMG05="KC"
    showinfo = model.StockQuery(oga41,sdate,edate,pn)
    logging.info(showinfo)
    TTstock = model.TTStockQ(IMG05)
    logging.info(TTstock)
    for stock in showinfo:
        for t in TTstock:
            if stock['PN'] == t['IMG01'] and stock['LOTNO'] == t['IMG04']:
                stock['IMG10'] = t['IMG10']
                break  # 找到匹配後跳出內層迴圈
    pnum =""
    df = pd.DataFrame(showinfo)
    logging.info(df)
    grouped = df.groupby('PN', sort=True)
    showlist = list()
    # Group by PN 並計算 PWET 和 PICS 總和，再依 PN 排序
    ct =0

    for pnum, group in grouped:
        data = df[df['PN'] == pnum]
        logging.info(data)
        for index, row in data.iterrows():
            if(ct==0):
               ldata={'PN':row['PN'],'PR_NAME':row['PR_NAME'],'FS':row['FS'],'SM_DATE':row['SM_DATE'],'LOTNO':row['LOTNO'],'PICS':row['PICS'],'PWET':row['PWET'],'NWET':row['NWET'],'IMG10':row['IMG10'],'PR_SIZE':row['PR_SIZE']}
            else:
               ldata={'PN':row['PN'],'PR_NAME':row['PR_NAME'],'FS':row['FS'],'SM_DATE':row['SM_DATE'],'LOTNO':row['LOTNO'],'PICS':row['PICS'],'PWET':row['PWET'],'NWET':row['NWET'],'IMG10':row['IMG10'],'PR_SIZE':row['PR_SIZE']}
            if ldata:
                showlist.append(ldata)
            ct +=1
            
        ct=0

    return showlist
    
def generate_excel(datalist,fname,header):
    
    output_file = fname + datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.xlsx") 
    #date_object = datetime.datetime.strptime(immud13, '%Y-%m-%d') + timedelta(days=1)
    
    workbook = Workbook()
    #header =["料號","品名","氣水冷","生產日","單位","批號","件數","重量"]
        
    sheet = workbook.active
    if datalist :
        header_row = list(datalist[0].keys())
        sheet.append(header)
    
        
    # Write the list to the sheet
        for item  in datalist:
            row_data = [item[key] for key in header_row]
            sheet.append(row_data)
          
        sheet.column_dimensions["A"].width = 12
        sheet.column_dimensions["B"].width = 36
        sheet.column_dimensions["C"].width = 10
        sheet.column_dimensions["D"].width = 14
        sheet.column_dimensions["E"].width = 9
        sheet.column_dimensions["F"].width = 16
        sheet.column_dimensions["G"].width = 12
        sheet.column_dimensions["H"].width = 12
        
                        
        #Header高度
        sheet.row_dimensions[1].height = 22
        font = Font(bold=True, size=14)
        for cell in sheet[1]:
            cell.font = font
            
        #for cell in sheet["C"]:
        #    cell.number_format = "@"
            
    
        #head Color
        fill_gen = PatternFill("solid", start_color="FFFF00")
        for row in sheet["A1:J1"]:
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
    