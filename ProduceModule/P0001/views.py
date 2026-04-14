from django.shortcuts import render,HttpResponse
from django.http import JsonResponse
import json,threading,datetime
import pandas as pd
import numpy as np
import xml.etree.ElementTree as ET
import logging
from main.views import user_require
from model import KR_SMbarcode01,KR_SMfactor
from P0001 import model


log_filename = 'APIScan-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\python\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')
                        
# Create your views here.

#網站入口
@user_require
def main(request):
    if request.method == 'GET':
        return render(request,'P0001/main.html')

def produce(request):
    if request.POST.get('en') == '':
        return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

    smb = KR_SMbarcode01.SMbarcode()
    smb.beh_no = request.POST.get('en')
    smb.GETDATE = request.POST.get('date')
    smb.status = request.POST.get('status')
    smf = KR_SMfactor.SMfactor()
    smf.barcode_en = request.POST['en']
    smf_data = smf.get_en()[0]

    dict_q = list()
    xmc, columns = model.XMC_FILE(request.POST['date'])
    column = [row[0] for row in columns]
    xmc_db = pd.DataFrame(np.array(xmc), columns=column) if xmc else pd.DataFrame(columns=column)
    cargo, columns = model.Selldata(smf_data['FA_no'],request.POST['date'])
    """if cargo:#有可能當天都沒有出貨單
        column = [row[0] for row in columns]
        cargo_db = pd.DataFrame(np.array(cargo), columns=column)
        for row in smb.produce():
            amount = cargo_db[
                      (cargo_db["OGB04"] == row['PR_NO']) &
                      (cargo_db["OGBUD02"] == row['PR_SIZE']) &
                      (cargo_db.OGB092.str.startswith(row['SM_DATE'].strftime("%Y%m%d")[2:]+smf_data['tt_facno']))
                  ].drop(columns=['OGB04','OGBUD02','OGB092']).values
            if amount.size != 0:
                amountSum = amount.astype(float).sum(axis=0)
                row['SalesAmount'] = amountSum[0]
                row['SalesWeight'] = '%.2f' % amountSum[1]
            price = xmc_db[xmc_db["XMC06"]==row['PR_NO']]['XMC08'].values

            row['price'] = price[0] if price.size else 0
            dict_q.append(row)
    else:
        dict_q = smb.produce()"""

    column = [row[0] for row in columns]
    cargo_db = pd.DataFrame(np.array(cargo), columns=column) if cargo else pd.DataFrame(columns=column)

    data, columns = model.orderdata2(request.POST['date'])
    column = [row[0] for row in columns]
    orderData = pd.DataFrame(np.array(data), columns=column) if data else pd.DataFrame(columns=column)
    #prodlist = None
    #if request.POST['en']=='I' or  request.POST['en']=='N' :
    #    en ='C06'
    #    if request.POST['en']=='N':
    #        en ='N06'
    #    smb.beh_no = en
    #    prodlist = smb.producelist()
    #else:
    #    prodlist = smb.produce()
    
    if request.POST['en']=='F':
        smbinfo =smb.produceFS()
    elif request.POST['en']=='D':
        smbinfo =smb.produceDong()
    else :
        smbinfo =smb.produce()
        
    for row in smbinfo:
        #出貨數量、重量
        
        if(len(row['CAR_NO'])==4):
            behno= row['CAR_NO']
        else:
            behno= smf_data['tt_facno']
        #if(smf_data['tt_facno']=="C"):
        #    behno="KHNN"
        amount = cargo_db[
            (cargo_db["OGB04"] == row['PR_NO']) &
            (cargo_db["OGBUD02"] == row['PR_SIZE']) &
            (cargo_db.OGB092.str.startswith(row['SM_DATE'].strftime("%Y%m%d")[2:] + behno))
            ].drop(columns=['OGB04', 'OGBUD02', 'OGB092']).values
        
        if amount.size != 0:
            amountSum = amount.astype(float).sum(axis=0)
            
            if np.isnan(amountSum[0]):
                logging.info(np.isnan(amountSum[0]))
                row['SalesAmount'] = 0
                row['SalesWeight'] = '0'
            else :
                
                row['SalesAmount'] = amountSum[0]
                row['SalesWeight'] = '%.2f' % amountSum[1]

            
        
        price = xmc_db[xmc_db["XMC06"] == row['PR_NO']]['XMC08'].values


        #訂單數量
        dataClean = orderData[orderData["OEB04"] == row["PR_NO"]].dropna()
        orderAmount = dataClean["OEBUD10"].values
        if orderAmount.size != 0:
            orderSum = orderAmount.astype(float).sum(axis=0)
            row['orderAmount'] = orderSum
        else:
            row['orderAmount'] = 0

        row['price'] = price[0] if price.size else 0
        dict_q.append(row)

    return JsonResponse(dict_q,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')

def orderInformation(request):
    table = ET.Element('table')
    table.set("class", "table")
    thead = ET.SubElement(table, 'thead')
    thead.set("class", "thead-dark")
    th = [
        "訂單單號",
        "客戶編號",
        "客戶名稱",
        "約定交貨日",
        "件數",
        "出貨數量",
        "單價",
    ]
    for i in range(len(th)):
        thSet = ET.SubElement(thead,"th")
        thSet.text = th[i]
    tbody = ET.SubElement(table, "tbody")
    index = 0
    odata =  model.orderdata(request.POST['order'],request.POST['date'],request.POST['prsize'])
    logging.info(odata)
    # 判斷 odata 是否為空值
    #if not odata :  # 如果 odata 為空（空列表、空元組、None 等）
    #    odata = model.orderdata1(request.POST['order'], request.POST['date']) 

    for row in odata:
        tr = ET.SubElement(tbody, "tr")
        tr.set("data-index", str(index))
        index += 1
        td = [
            str(row['OEB01']),
            str(row['OEA03']),
            str(row['OCC02']),
            str(row['OEB15']),
            str("" if row['OEBUD10'] == None else row['OEBUD10']),
            str("" if row['OEB917'] == None else row['OEB917']),
            str("" if row['OEB13'] == None else row['OEB13']),
        ]
        for i in range(len(td)):
            tdSet = ET.SubElement(tr,"td")
            tdSet.text = td[i]
    return HttpResponse(ET.tostring(table))

def orderInfo(request):
    logging.info('-------------------orderInfo----------------')
    table = ET.Element('table')
    table.set("class", "table")
    thead = ET.SubElement(table, 'thead')
    thead.set("class", "thead-dark")
    th = [
        "訂單單號",
        "客戶編號",
        "客戶名稱",
        "約定交貨日",
        "件數",
        "出貨數量",
        "單價",
        "標籤單位",
    ]
    for i in range(len(th)):
        thSet = ET.SubElement(thead,"th")
        thSet.text = th[i]
    tbody = ET.SubElement(table, "tbody")
    index = 0
    odata =  model.orderdata1(request.POST['order'],request.POST['date'],request.POST['prsize'])
    
    logging.info(odata)
    logging.info(request.POST['prsize'])
    # 判斷 odata 是否為空值
    #if not odata :  # 如果 odata 為空（空列表、空元組、None 等）
    #    odata = model.orderdata1(request.POST['order'], request.POST['date']) 
    flist = [row for row in odata if (row.get('OGBUD02') == request.POST['prsize'] or row.get('OGBUD02')==None )]
    logging.info(flist)
    if flist :
       
        for row in flist:
            tr = ET.SubElement(tbody, "tr")
            tr.set("data-index", str(index))
            index += 1
            td = [
                str(row['OEB01']),
                str(row['OEA03']),
                str(row['OCC02']),
                str(row['OEB15']),
                str("" if row['OEBUD10'] == None else row['OEBUD10']),
                str("" if row['OEB917'] == None else row['OEB917']),
                str("" if row['OEB13'] == None else row['OEB13']),
                str("" if row['OGBUD02'] == None else row['OGBUD02']),
            ]
            for i in range(len(td)):
                tdSet = ET.SubElement(tr,"td")
                tdSet.text = td[i]
    return HttpResponse(ET.tostring(table))
