from django.shortcuts import render,HttpResponse
from django.http import JsonResponse
import json,threading
import time, datetime
from main.views import user_require
from S0014 import model
from model import KR_SMfactor
import logging
import pandas as pd

# Create your views here.
programName = 'S0014'
log_filename = 'S0014-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\Python\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')
                        
#網站入口
@user_require
def main(request):
    if request.method == 'GET':
        return render(request,'main.html')


def NoshipData(request):
    if request.POST['en'] == '':
        return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    oga41=""
    beh_no = request.POST['en']
    if (beh_no == "N" or beh_no == "I"):
        oga41 = "C10119"
    elif (beh_no == "G"):
        oga41 = "C10021"
    elif (beh_no == "Y"):
        oga41 = "C10023"
    elif (beh_no == "D"):
        oga41 = "C20003"
                
    
    ls = model.boxData(oga41,request.POST['date'])
    pickdata = model.pickdata(oga41,request.POST['date'])
    logging.info(ls)
    logging.info(pickdata)
    df = pd.DataFrame(ls)
    #grouped = df.groupby(['OGB04', 'OGB092'])['OGBUD08']
    grouped = df.groupby(['OGB04', 'OGB092'])['OGBUD08'].sum().reset_index()
    
    showinfo =list()
    # 遍历分组后的数据
    #for group_keys, group_data in grouped:
    for index, row in grouped.iterrows():

        ogb04 = row['OGB04']
        ogbud08 = row['OGBUD08']
        ogb092 = row['OGB092']
        #ogb04, ogb092 = group_keys  # 解包 group_keys
        #logging.info(OGBUD08)  
        #logging.info(ogb092) 
        picks = [item for item in pickdata if item['TC_SFE07'] == ogb04 and item['TC_SFE10'] == ogb092]
        total_sfe16 = sum(item['TC_SFE16'] for item in pickdata if item['TC_SFE07'] == ogb04 and item['TC_SFE10'] == ogb092)
        if picks:
            for pls in picks:
                ima02=""
                if int(total_sfe16)>=int(ogbud08):
                    ima02 = "<font color='LightSeaGreen'><b>"+pls['TC_SFE07']+"</b></font>"
                else:
                    ima02 = pls['TC_SFE07']
                    showitem ={'PICKTYPE': '', '': '', 'OGA01': "<font color='Red'><b>發料日"+pls['TC_SFB13']+"</b></font>", 'OGA02': '', 'OGA69': "<font color='Red'><b></b></font>", 'OGB01': '', 'OGBUD08': pls['TC_SFE16'], 'OCC02': '', 'OGB04': ima02, 'OGB06': '', 'OGA04': '', 'OGAPOST': '', 'OGB092': pls['TC_SFE10'], 'OGB910': '', 'SFE01': '', 'SFEQTY': 0}
                    showinfo.append(showitem)
            
        result = [item for item in ls if item['OGB04'] == ogb04 and item['OGB092'] == ogb092]
        if result:
            for rls in result:
                if int(total_sfe16)>=int(ogbud08):
                    rls["OGA01"] = "<font color='LightSeaGreen'><b>"+rls["OGA01"]+"</b></font>"
                    rls["OGB04"] = "<font color='LightSeaGreen'><b>"+rls["OGB04"]+"</b></font>"
                    rls["OGB06"] = "<font color='LightSeaGreen'><b>"+rls["OGB06"]+"</b></font>"
                else:
                    showinfo.append(rls)
        #logging.info(result)
        
    '''
    for l in ls:
        for p in pickdata:
        # 比对 ls 的 OGB04 和 plist 的 TC_SFE07 以及 ls 的 OGB092 和 plist 的 TC_SFE10
            if l['OGB04'] == p['TC_SFE07'] and l['OGB092'] == p['TC_SFE10']:
                if int(l['OGBUD08']) == int(p['TC_SFE16']):
                    l['OGA01'] = "<font color='Red'>  <b>"+l['OGA01']+"</b></font>"
                    l['OGB04'] = "<font color='Red'>  <b>"+l['OGB04']+"</b></font>"
                    l['OGB06'] = "<font color='Red'>  <b>"+l['OGB06']+"</b></font>"
                else:
                    l['OGA01'] = "<font color='Green'>  <b>"+l['OGA01']+"</b></font>"
                    l['OGB04'] = "<font color='Green'>  <b>"+l['OGB04']+"</b></font>"
                    l['OGB06'] = "<font color='Green'>  <b>"+l['OGB06']+"</b></font>"
                
                
                l['SFEQTY'] = p['TC_SFE16']
    '''        
    return JsonResponse(showinfo, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    
def shippingData(request):
    if request.POST['en'] == '':
        return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    oga41=""
    beh_no = request.POST['en']
    if (beh_no == "N" or beh_no == "I"):
        oga41 = "C10119"
    elif (beh_no == "G"):
        oga41 = "C10021"
    elif (beh_no == "Y"):
        oga41 = "C10023"
    elif (beh_no == "D"):
        oga41 = "C20003"
                
    
    ls = model.boxData(oga41,request.POST['date'])
    pickdata = model.pickdata(oga41,request.POST['date'])
    logging.info(ls)
    logging.info(pickdata)
    df = pd.DataFrame(ls)
    #grouped = df.groupby(['OGB04', 'OGB092'])['OGBUD08']
    grouped = df.groupby(['OGB04', 'OGB092'])['OGBUD08'].sum().reset_index()
    showinfo =list()
    ogb08=""
    # 遍历分组后的数据
    #for group_keys, group_data in grouped:
    for index, row in grouped.iterrows():

        ogb04 = row['OGB04']
        ogbud08 = row['OGBUD08']
        ogb092 = row['OGB092']
        #ogb04, ogb092 = group_keys  # 解包 group_keys
        #logging.info(OGBUD08)  
        logging.info(ogb092) 
        picks = [item for item in pickdata if item['TC_SFE07'] == ogb04 and item['TC_SFE10'] == ogb092]
        total_sfe16 = sum(item['TC_SFE16'] for item in pickdata if item['TC_SFE07'] == ogb04 and item['TC_SFE10'] == ogb092)
        if picks:
            for pls in picks:
                ima02=""
                if int(ogbud08)==int(total_sfe16):
                    ima02 = "<font color='LightSeaGreen'><b>"+pls['TC_SFE07']+"</b></font>"
                else:
                    ima02 = pls['TC_SFE07']
                ogb08 = "<font color='Red'><b>"+ str(pls['TC_SFE16'])+"</b></font>"
                showitem ={'PICKTYPE': '', '': '', 'OGA01': "<font color='Red'><b>發料日"+pls['TC_SFB13']+"</b></font>", 'OGA02': '', 'OGA69': "<font color='Red'><b></b></font>", 'OGB01': '', 'OGBUD08': ogb08, 'OCC02': '', 'OGB04': ima02, 'OGB06': '', 'OGA04': '', 'OGAPOST': '', 'OGB092': pls['TC_SFE10'], 'OGB910': '', 'SFE01': '', 'SFEQTY': 0}
                showinfo.append(showitem)
            
        result = [item for item in ls if item['OGB04'] == ogb04 and item['OGB092'] == ogb092]
        if result:
            for rls in result:
                if int(ogbud08)==int(total_sfe16):
                    rls["OGA01"] = "<font color='LightSeaGreen'><b>"+rls["OGA01"]+"</b></font>"
                    rls["OGB04"] = "<font color='LightSeaGreen'><b>"+rls["OGB04"]+"</b></font>"
                    rls["OGB06"] = "<font color='LightSeaGreen'><b>"+rls["OGB06"]+"</b></font>"
                showinfo.append(rls)
        #logging.info(result)
        
    '''
    for l in ls:
        for p in pickdata:
        # 比对 ls 的 OGB04 和 plist 的 TC_SFE07 以及 ls 的 OGB092 和 plist 的 TC_SFE10
            if l['OGB04'] == p['TC_SFE07'] and l['OGB092'] == p['TC_SFE10']:
                if int(l['OGBUD08']) == int(p['TC_SFE16']):
                    l['OGA01'] = "<font color='Red'>  <b>"+l['OGA01']+"</b></font>"
                    l['OGB04'] = "<font color='Red'>  <b>"+l['OGB04']+"</b></font>"
                    l['OGB06'] = "<font color='Red'>  <b>"+l['OGB06']+"</b></font>"
                else:
                    l['OGA01'] = "<font color='Green'>  <b>"+l['OGA01']+"</b></font>"
                    l['OGB04'] = "<font color='Green'>  <b>"+l['OGB04']+"</b></font>"
                    l['OGB06'] = "<font color='Green'>  <b>"+l['OGB06']+"</b></font>"
                
                
                l['SFEQTY'] = p['TC_SFE16']
    '''        
    return JsonResponse(showinfo, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')

def pickAdd(request):

    logging.info('---------Add WO------------------')
    if request.POST['WO'] == '':
        return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    
    pdata = json.loads(request.POST.get('pdata'))
    sfb13= request.POST.get('date')
    date_obj = datetime.datetime.strptime(sfb13, "%Y-%m-%d")

    # 格式化為所需格式 "2412"
    wodate = date_obj.strftime("%y%m")

    behno = request.POST['en']
    beh="Y"
    if(behno=="Y" ):
        beh="Q"
    elif (behno=="G" ):
        beh="C"
    logging.info(wodate)
    pn = request.POST.get('PN')
    cerf = request.POST.get('cerf')
    
        
    #使用箱料號取得上次工單號
    sfbnum = model.getpicksfb(pn)
    logging.info(sfbnum)
    #使用date 取得最大號工單號
    #TC_SFE01
    
    newno = beh+"S015-" + wodate +"0001"
    sfbinfo = model.getsfb01(beh,wodate)
    
    if sfbinfo and sfbinfo[0]['SFB01']:
        newno =getsfbnum(sfbinfo[0]['SFB01'])
        
    logging.info(sfbinfo) 
    
    # old work number
    sfb01 ="" 
    if sfbnum and sfbnum[0]['TC_SFE01']:
        sfb01 = sfbnum[0]['TC_SFE01']
        
    #找不到工單號
    if sfb01 =="":
        return JsonResponse('Error', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    
    ogblist=list()
    sqlstr=""
    sql_template = """Insert into kv.ogbimn_file(imn01,imn02,sfb01,sfb05) values(:1,:2,:3,'') """
    logging.info(pdata[0]['OGB04']) 
    
    
    for item in pdata:
        logging.info(item['OGB04'])
        if pn == item['OGB04']:
            ldata = (item['OGA01'],item['OGB03'],newno)
            ogblist.append(ldata)
        
    if len(ogblist)>0:
        logging.info(ogblist) 
        #20241216
        model.insOGBIMN(sql_template,ogblist)
        
    #copy SFA_file    
    isql = f"""insert into kv.sfa_file(SFA01,SFA02,SFA03,SFA04,SFA05,SFA06,SFA061,SFA062,SFA063,SFA064,SFA065,SFA066,SFA07,SFA08,SFA09,SFA10,SFA11,SFA12,SFA13,SFA14,SFA15,SFA16,SFA161,SFA25,SFA26,SFA27,SFA28,SFA29,SFA30,SFA31,SFA91,SFA92,SFA93,SFA94,SFA95,SFA96,SFA97,SFA98,SFA99,SFA100,SFAACTI,SFA32,SFAUD01,SFAUD02,SFAUD03,SFAUD04,SFAUD05,SFAUD06,SFAUD07,SFAUD08,SFAUD09,SFAUD10,SFAUD11,SFAUD12,SFAUD13,SFAUD14,SFAUD15,SFA36,SFAPLANT,SFALEGAL,SFA012,SFA013)
    select '{newno}' as SFA01,SFA02,SFA03,SFA04,SFA05,0 as SFA06,SFA061,0 as SFA062,0 as SFA063,0 as SFA064,0 as SFA065,SFA066,SFA07,SFA08,SFA09,SFA10,SFA11,SFA12,SFA13,SFA14,SFA15,SFA16,SFA161,SFA25,SFA26,SFA27,SFA28,SFA29,SFA30,SFA31,SFA91,SFA92,SFA93,SFA94,SFA95,SFA96,SFA97,SFA98,SFA99,SFA100,SFAACTI,SFA32,SFAUD01,SFAUD02,SFAUD03,SFAUD04,SFAUD05,SFAUD06,SFAUD07,SFAUD08,SFAUD09,SFAUD10,SFAUD11,SFAUD12,SFAUD13,SFAUD14,SFAUD15,SFA36,SFAPLANT,SFALEGAL,SFA012,SFA013
    from kv.sfa_file
    where sfa01='{sfb01}'
    """
    logging.info(isql)
    #20241216
    model.insSFAB(isql)
    #copy SFB_file    
    isql = f"""
        insert into sfb_file (SFB01,SFB02,SFB03,SFB04,SFB05,SFB06,SFB07,SFB071,SFB08,SFB081,SFB09,SFB10,SFB11,SFB111,SFB12,SFB121,SFB122,SFB13,SFB14,SFB15,SFB16,SFB17,SFB18,SFB19,SFB20,SFB21,SFB22,SFB221,SFB222,SFB23,SFB24,SFB25,SFB251,SFB26,SFB27,SFB271,SFB28,SFB29,SFB30,SFB31,SFB32,SFB33,SFB34,SFB35,SFB36,SFB37,SFB38,SFB39,SFB40,SFB41,SFB42,SFB81,SFB82,SFB85,SFB86,SFB87,SFB88,SFB91,SFB92,SFB93,SFB94,SFB95,SFB96,SFB97,SFB98,SFB99,SFB100,SFB101,SFBACTI,SFBUSER,SFBGRUP,SFBMODU,SFBDATE,SFB1001,SFB1002,SFB1003,SFB102,SFB50,SFB51,SFB103,SFBUD01,SFBUD02,SFBUD03,SFBUD04,SFBUD05,SFBUD06,SFBUD07,SFBUD08,SFBUD09,SFBUD10,SFBUD11,SFBUD12,SFBUD13,SFBUD14,SFBUD15,SFB43,SFB44,SFBMKSG,SFBPLANT,SFBLEGAL,SFBORIU,SFBORIG
    ,SFB104,SFB919,SFB89)
    select '{newno}' as SFB01,SFB02,SFB03,'1' as SFB04,SFB05,SFB06,SFB07,to_date('{sfb13}','yyyy/mm/dd') as SFB071,SFB08,0 as SFB081,0 as SFB09,SFB10,SFB11,SFB111,0 as SFB12,SFB121,SFB122,to_date('{sfb13}','yyyy/mm/dd') as SFB13,SFB14,to_date('{sfb13}','yyyy/mm/dd')  as SFB15,SFB16,SFB17,SFB18,SFB19,SFB20,SFB21,NULL as SFB22,NULL as SFB221,SFB222,SFB23,SFB24,NULL as SFB25,SFB251,SFB26
    ,SFB27,SFB271,NULL as SFB28,SFB29,SFB30,SFB31,SFB32,SFB33,SFB34,SFB35,NULL as SFB36,NULL as SFB37,NULL as SFB38,SFB39,SFB40,SFB41,SFB42,to_date('{sfb13}','yyyy/mm/dd') as SFB81
    ,SFB82,NULL as SFB85,NULL as SFB86,'N' as SFB87,SFB88,NULL as SFB91,NULL as SFB92,SFB93,SFB94,SFB95,SFB96,SFB97,SFB98,SFB99,SFB100,NULL as SFB101,SFBACTI,SFBUSER,SFBGRUP,SFBMODU,to_date('{sfb13}','yyyy/mm/dd') as SFBDATE,SFB1001,SFB1002,SFB1003
    ,SFB102,SFB50,SFB51,NULL as SFB103,SFBUD01,SFBUD02,'{cerf}' as SFBUD03,SFBUD04,'0' as SFBUD05,SFBUD06,SFBUD07,SFBUD08,SFBUD09,SFBUD10,SFBUD11,SFBUD12,to_date('{sfb13}','yyyy/mm/dd') as SFBUD13,SFBUD14,SFBUD15,0 as SFB43
    ,SFB44,'N' as SFBMKSG,SFBPLANT,SFBLEGAL,SFBORIU,SFBORIG,'N' as SFB104,NULL as SFB919,NULL as SFB89
    from kv.sfb_file
    where sfb01='{sfb01}'
    """
    logging.info(isql)
    #20241216
    model.insSFAB(isql)
    
    """
    insert into kv.sfa_file(SFA01,SFA02,SFA03,SFA04,SFA05,SFA06,SFA061,SFA062,SFA063,SFA064,SFA065,SFA066,SFA07,SFA08,SFA09,SFA10,SFA11,SFA12,SFA13,SFA14,SFA15,SFA16,SFA161,SFA25,SFA26,SFA27,SFA28,SFA29,SFA30,SFA31,SFA91,SFA92,SFA93,SFA94,SFA95,SFA96,SFA97,SFA98,SFA99,SFA100,SFAACTI,SFA32,SFAUD01,SFAUD02,SFAUD03,SFAUD04,SFAUD05,SFAUD06,SFAUD07,SFAUD08,SFAUD09,SFAUD10,SFAUD11,SFAUD12,SFAUD13,SFAUD14,SFAUD15,SFA36,SFAPLANT,SFALEGAL,SFA012,SFA013)
    select '{newno}' as SFA01,SFA02,SFA03,SFA04,SFA05,0 as SFA06,SFA061,0 as SFA062,0 as SFA063,0 as SFA064,0 as SFA065,SFA066,SFA07,SFA08,SFA09,SFA10,SFA11,SFA12,SFA13,SFA14,SFA15,SFA16,SFA161,SFA25,SFA26,SFA27,SFA28,SFA29,SFA30,SFA31,SFA91,SFA92,SFA93,SFA94,SFA95,SFA96,SFA97,SFA98,SFA99,SFA100,SFAACTI,SFA32,SFAUD01,SFAUD02,SFAUD03,SFAUD04,SFAUD05,SFAUD06,SFAUD07,SFAUD08,SFAUD09,SFAUD10,SFAUD11,SFAUD12,SFAUD13,SFAUD14,SFAUD15,SFA36,SFAPLANT,SFALEGAL,SFA012,SFA013
    from kv.sfa_file
    where sfa01='{sfb01}'
    
    insert into sfb_file (SFB01,SFB02,SFB03,SFB04,SFB05,SFB06,SFB07,SFB071,SFB08,SFB081,SFB09,SFB10,SFB11,SFB111,SFB12,SFB121,SFB122,SFB13,SFB14,SFB15,SFB16,SFB17,SFB18,SFB19,SFB20,SFB21,SFB22,SFB221,SFB222,SFB23,SFB24,SFB25,SFB251,SFB26,SFB27,SFB271,SFB28,SFB29,SFB30,SFB31,SFB32,SFB33,SFB34,SFB35,SFB36,SFB37,SFB38,SFB39,SFB40,SFB41,SFB42,SFB81,SFB82,SFB85,SFB86,SFB87,SFB88,SFB91,SFB92,SFB93,SFB94,SFB95,SFB96,SFB97,SFB98,SFB99,SFB100,SFB101,SFBACTI,SFBUSER,SFBGRUP,SFBMODU,SFBDATE,SFB1001,SFB1002,SFB1003,SFB102,SFB50,SFB51,SFB103,SFBUD01,SFBUD02,SFBUD03,SFBUD04,SFBUD05,SFBUD06,SFBUD07,SFBUD08,SFBUD09,SFBUD10,SFBUD11,SFBUD12,SFBUD13,SFBUD14,SFBUD15,SFB43,SFB44,SFBMKSG,SFBPLANT,SFBLEGAL,SFBORIU,SFBORIG
    ,SFB104,SFB919,SFB89)
    select '{newno}' as SFB01,SFB02,SFB03,'1' as SFB04,SFB05,SFB06,SFB07,sysdate as SFB071,SFB08,0 as SFB081,0 as SFB09,SFB10,SFB11,SFB111,0 as SFB12,SFB121,SFB122,sysdate as SFB13,SFB14,sysdate as SFB15,SFB16,SFB17,SFB18,SFB19,SFB20,SFB21,NULL as SFB22,NULL as SFB221,SFB222,SFB23,SFB24,NULL as SFB25,SFB251,SFB26
    ,SFB27,SFB271,NULL as SFB28,SFB29,SFB30,SFB31,SFB32,SFB33,SFB34,SFB35,NULL as SFB36,NULL as SFB37,NULL as SFB38,SFB39,SFB40,SFB41,SFB42,to_date('{date}','yyyy/mm/dd') as SFB81
    ,SFB82,NULL as SFB85,NULL as SFB86,'N' as SFB87,SFB88,NULL as SFB91,NULL as SFB92,SFB93,SFB94,SFB95,SFB96,SFB97,SFB98,SFB99,SFB100,NULL as SFB101,SFBACTI,SFBUSER,SFBGRUP,SFBMODU,sysdate as SFBDATE,SFB1001,SFB1002,SFB1003
    ,SFB102,SFB50,SFB51,NULL as SFB103,SFBUD01,SFBUD02,SFBUD03,SFBUD04,'0' as SFBUD05,SFBUD06,SFBUD07,SFBUD08,SFBUD09,SFBUD10,SFBUD11,SFBUD12,sysdate as SFBUD13,SFBUD14,SFBUD15,0 as SFB43
    ,SFB44,'N' as SFBMKSG,SFBPLANT,SFBLEGAL,SFBORIU,SFBORIG,'N' as SFB104,NULL as SFB919,NULL as SFB89
    from kv.sfb_file
    where sfb01='{sfb01}'
    //取最新發料的工單號做複製
    insert into kv.ogbimn_file(imn01,imn02,sfb01,sfb05)
    
    select max(tc_sfe01) as tc_sfe01 from kv.TC_SFE_FILE_BOX_V
    where tc_imb01='2BB6206H'
    and tc_sfb13>sysdate-180
    
    select max(sfb01) as sfb01 from kv.sfb_file 
    where sfb05 in (
    select bmm01 from kv.bmm_file where bmm03='2BB6206H')
    and sfb01 like 'YS015-2411%'
    --and rownum <2
    --group by 
    order by sfb15 desc
    """
    return JsonResponse('',safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')

def getsfbnum(sfb01):
    # 提取後四位數字
    last_four = sfb01[-4:]
    new_last_four = str(int(last_four) + 1).zfill(4)  # 保持四位數字格式
    return sfb01[:-4] + new_last_four
    
def shippingUp(request):
    shipping = json.loads(request.POST['shipping'])
    ls = str()
    for row in shipping:
        ls += "'" + row['SAGOOD_no'] + "'" + ","
    ls = ls[:-1]
    model.shippingUp(ls)
    return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')