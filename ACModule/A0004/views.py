from django.shortcuts import render,HttpResponse
from django.http import JsonResponse
import json,threading
import logging
import time, datetime
from main.views import user_require
from model import WS_Product,WS_WorkSheetProduct
from A0004 import model
from model.Common import Common
from itertools import groupby
from operator import itemgetter
import io
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import math


log_filename = 'APIScan-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\Test\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')
                        
#網站入口
@user_require
def main(request):
    logging.info('-----main-------' +str(request.method))

    if request.method == 'GET':
        userrgt = request.session.get('user_permissions', [])
        #userrgt.sort(key=itemgetter('moduno', 'modudesc'))

        # **使用 groupby() 進行分組**
        grouped_data = {
            key: list(items)
            for key, items in groupby(userrgt, key=itemgetter('moduno', 'modudesc'))
        }
        logging.info(grouped_data)
        menustr=""
        menustr = Common.getmenu(grouped_data)

        return render(request,'A0004.html',{"menustr": menustr})

def aacrptzch(request):
    if request.method == 'POST':
        tbid = request.POST.get('tbid',None)
        obj = json.loads(request.POST['data'])
        logging.info('-------pickMin----------')
        logging.info(tbid)
        logging.info(obj)
        Addlist = []
        Updlist = []
        Updsql = "update dbo.aacrptzch set itemname=?  where [tbid]=? and [seqno]=? "
    
        
        Inssql = """Insert dbo.aacrptzch(seqno,tbid,orderseq,itemname) 
            values(newid(),?,?,?) """
            
        for row in obj:
            if row['MSTATUS'] =="N":
                ldata = (row['ITEMNAME'],tbid,row['SEQNO'])
                Addlist.append(ldata)
            elif row['MSTATUS']== "U":
                ldata = (tbid,row['ORDERSEQ'],row['ITEMNAME'])
                Updlist.append(ldata)
        if len(Inssql)>0:
            model.up_SQL(Inssql,Addlist)
            
        if len(Updsql)>0:
            model.up_SQL(Updsql,Updlist)
                
    return JsonResponse('',safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
    
def ACNO(request):
    if request.method == 'POST':
        comp = request.session['comp']
        logging.info('-----------------ACNO--------------')
        #acnum = request.POST.get('acno','')
        stype = request.POST.get('stype','')
        acnolist = list()
        if (stype=="1"):
            acnolist = model.PJlist(comp)
        else:
            acnolist = model.ACNO(comp)
        
        return JsonResponse(acnolist,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
        
def aacrptzci(request):
    if request.method == 'POST':
        tbid = request.POST.get('tbid',None)
        seqno = request.POST.get('seqno',None)
        obj = json.loads(request.POST['data'])
        logging.info('-------pickMin----------')
        logging.info(tbid)
        logging.info(obj)
        Addlist = []
        Updlist = []
        Updsql = """update dbo.aacrptzci set sortno=?,acno=?,acrela=?,isacno=?  where [tbid]=? and [oseqno]=? """
        
       
        Inssql = """Insert dbo.aacrptzci(thisseqno,oseqno,sortno,acno,tbid,acrela,isacno) 
            values(newid(),?,?,?,?,?,?) """
            
        for row in obj:
            if row['STATUS']== "N":
                ldata = ('{'+str(seqno)+'}',row['SORTNO'],row['ACNO'],tbid,row['ACRELA'],row['ISACNO'])
                Addlist.append(ldata)
            elif row['STATUS'] =="U":
                ldata = (row['SORTNO'],tbid,row['ACNO'],row['ACRELA'],row['ISACNO'],tbid,'{'+str(seqno)+'}')
                Updlist.append(ldata)
        if len(Inssql)>0:
            logging.info(Addlist)
            #model.up_SQL(Inssql,Addlist)
            
        if len(Updsql)>0:
            logging.info(Updlist)
            #model.up_SQL(Updsql,Updlist)
                
    return JsonResponse('',safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
    
def ACPPList(request):
    logging.info('-----------------ACNO--------------')
    if request.method == 'POST':
        comp = request.session['comp']
        cpplist = model.ACPPList(comp)
        logging.info(cpplist)
        return JsonResponse(cpplist,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
    else:
        return JsonResponse('',safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
        
def PickMin(request):
    logging.info('---------CPNOList ---------------')
    if request.method == 'POST':
        comp = request.session['comp']
        cpnum = request.POST.get('cpnum',None)
        if cpnum==None or cpnum=='':
            return JsonResponse('',safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
        
        tbidlist = model.PickMin(comp,cpnum)
        #logging.info(tbidlist)
        return JsonResponse(tbidlist,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
    else:
        return JsonResponse('',safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
        
def export_pdf(request):
    comp = request.session.get('comp', '')
    cpno = request.POST.get('cpno', '').strip()
    
    # 建立一個存放 PDF 的記憶體緩衝區
    buffer = io.BytesIO()
    items_per_page = 11
    _FONT_REG  = r"D:\fonts\msjh.ttf"
    _FONT_BOLD = r"D:\fonts\msjhbd.ttc"
    
    # 定義「中一刀」尺寸：寬度 9.5 英吋 (241.3 mm)，高度 5.5 英吋 (139.7 mm)
    PAGE_WIDTH = 241.3 * mm
    PAGE_HEIGHT = 139.7 * mm
    
    # 取得資料
    data_list = model.getcplist(comp, cpno)
    
    if not data_list:
        return JsonResponse({'error': 'data is empty or Invalid request'}, status=400)
    
    logging.info(data_list)
    
    # 初始化 Canvas
    c = canvas.Canvas(buffer, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    
    # 註冊中文字型
    font_name = 'MSJH'
    try:
        pdfmetrics.registerFont(TTFont(font_name, _FONT_REG))
        pdfmetrics.registerFont(TTFont("MSJH-B", _FONT_BOLD))
    except Exception as e:
        print("找不到字型，請確認字型路徑", e)
        font_name = 'Helvetica' # 降級使用預設字型

    # 取出單頭資料 (假設這批資料都屬於同一張傳票)
    header_data = data_list[0]
    compname = header_data.get('compname', '')
    dodt = header_data.get('dodt', '')  # 取日期部分 YYYY-MM-DD
    cpno_val = header_data.get('cpno', '')

    # --- 換頁邏輯設定 ---
    
    total_items = len(data_list)
    total_pages = math.ceil(total_items / items_per_page) if total_items > 0 else 1
    
    total_debit = 0.0
    total_credit = 0.0

    # 欄位 X 座標設定 (移到外層共用)
    col_x = {
        'no': 13*mm,
        'acno': 20*mm,
        'acname': 44*mm,
        'remark': 85*mm,
        'debit': 150*mm,
        'credit': 180*mm
    }

    # 開始逐頁繪製
    for page_idx in range(total_pages):
        
        # 如果不是第一頁，先呼叫 showPage() 產生新頁面
        if page_idx > 0:
            c.showPage()
            
        # 注意：showPage() 之後，字型設定會重置，所以每頁都要重新設定字型與初始座標
        
        # --- 繪製標題區塊 ---
        hval = 9
        c.setFont(font_name, 18)
        c.drawCentredString(PAGE_WIDTH / 2, PAGE_HEIGHT - hval*mm, f"{compname}")
        hval += 9
        c.setFont(font_name, 16)
        c.drawCentredString(PAGE_WIDTH / 2, PAGE_HEIGHT - hval*mm, "會 計 傳 票")
        
        c.setFont(font_name, 12)
        hval += 7
        c.drawString(15*mm, PAGE_HEIGHT - hval*mm, f"傳票日期:{dodt}")
        c.drawString(155*mm, PAGE_HEIGHT - hval*mm, f"列印日期:{datetime.datetime.now().strftime("%Y-%m-%d")}")
        
        hval += 7
        c.drawString(15*mm, PAGE_HEIGHT - hval*mm, f"傳票單號:{cpno_val}")
        c.drawString(155*mm, PAGE_HEIGHT - hval*mm, f"頁次:{page_idx + 1} / {total_pages}")
        # --- 繪製明細表頭 ---
        hval += 8
        y_position = PAGE_HEIGHT - hval*mm
        
        # 畫頂部橫線
        c.setLineWidth(0.5)
        c.line(13*mm, y_position, PAGE_WIDTH - 15*mm, y_position)
        
        y_position -= 6*mm
        c.drawString(col_x['no'], y_position, "No")
        c.drawString(col_x['acno'], y_position, "科目代碼")
        c.drawString(col_x['acname'], y_position, "科目")
        c.drawString(col_x['remark'], y_position, "摘要")
        c.drawRightString(col_x['debit'] + 20*mm, y_position, "借方金額")
        c.drawRightString(col_x['credit'] + 20*mm, y_position, "貸方金額")
        
        y_position -= 2*mm
        # 畫底部橫線
        c.line(13*mm, y_position, PAGE_WIDTH - 15*mm, y_position)

        # --- 繪製單身明細 (取出該頁對應的 10 筆資料) ---
        y_position -= 6*mm
        start_idx = page_idx * items_per_page
        end_idx = start_idx + items_per_page
        page_data = data_list[start_idx:end_idx]

        for item in page_data:
            c.drawString(col_x['no'], y_position, str(item.get('sortno', '')))
            c.drawString(col_x['acno'], y_position, item.get('acno', ''))
            c.drawString(col_x['acname'], y_position, item.get('acname', ''))
            
            # 摘要可能很長，可以截斷
            remark = item.get('remark', '')[:20] 
            c.drawString(col_x['remark'], y_position, remark)
            
            debit = float(item.get('pdebit', 0))
            credit = float(item.get('pcredit', 0))
            
            # 累加總計 (迴圈只會走過每筆資料一次，所以直接累加沒問題)
            total_debit += debit
            total_credit += credit
            
            # 金額靠右對齊並加上千分位
            c.drawRightString(col_x['debit'] + 20*mm, y_position, f"{debit:,.2f}")
            c.drawRightString(col_x['credit'] + 20*mm, y_position, f"{credit:,.2f}")
            
            y_position -= 6*mm

        y_position -= 2*mm
        c.line(13*mm, y_position, PAGE_WIDTH - 15*mm, y_position) # 明細結束線
        # --- 繪製合計區塊與頁尾 (僅在最後一頁顯示) ---
        if page_idx == total_pages - 1:
            
            y_position -= 6*mm
            c.drawString(130*mm, y_position, "合計：")
            c.drawRightString(col_x['debit'] + 20*mm, y_position, f"{total_debit:,.2f}")
            c.drawRightString(col_x['credit'] + 20*mm, y_position, f"{total_credit:,.2f}")

            # 繪製頁尾 (簽核欄)
            footer_y = 15*mm
            c.drawString(20*mm, footer_y, "審核：___________________")
            c.drawString(100*mm, footer_y, "制單：___________________")

    # 結束繪製並儲存 PDF
    c.showPage()
    c.save()
    
    # 將指標移回開頭，準備回傳
    buffer.seek(0)
    response = HttpResponse(buffer, content_type='application/pdf')
    response['Content-Disposition'] = 'inline; filename=f"{cpno}_CPP.pdf"'
        
    return response

def export_pdf01(request):
    comp = request.session['comp']
    cpno = request.POST.get('cpno', '').strip()
    # 建立一個存放 PDF 的記憶體緩衝區
    buffer = io.BytesIO()
    _FONT_REG  = r"D:\fonts\msjh.ttf"
    _FONT_BOLD = r"D:\fonts\msjhbd.ttc"
    # 定義「中一刀」尺寸：寬度 9.5 英吋 (241.3 mm)，高度 5.5 英吋 (139.7 mm)
    PAGE_WIDTH = 241.3 * mm
    PAGE_HEIGHT = 139.7 * mm
    data_list = model.getcplist(comp,cpno)
    # 初始化 Canvas
    c = canvas.Canvas(buffer, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    
    # 註冊中文字型 (請確保字型檔案路徑正確，這裡假設使用微軟正黑體)
    # 如果在 Linux 伺服器，建議下載 NotoSansTC-Regular.ttf 並改用該路徑
    font_name = 'MSJH'
    try:
        # 請根據你專案的實際路徑調整，例如: 'static/fonts/msjh.ttc'
        #pdfmetrics.registerFont(TTFont(font_name, 'msjh.ttc')) 
        pdfmetrics.registerFont(TTFont(font_name,   _FONT_REG))
        pdfmetrics.registerFont(TTFont("MSJH-B", _FONT_BOLD))

    except Exception as e:
        print("找不到字型，請確認字型路徑", e)
        # 降級使用預設字型 (中文會變成黑方塊)
        font_name = 'Helvetica'

    if not data_list:
        return JsonResponse({'error': 'data is empty or Invalid request'}, status=400)
    logging.info(data_list)
    # 取出單頭資料 (假設這批資料都屬於同一張傳票)
    header_data = data_list[0]
    compname = header_data.get('compname', '')
    dodt = header_data.get('dodt', '')  # 取日期部分 YYYY-MM-DD
    cpno = header_data.get('cpno', '')
    hval=15
    # --- 繪製標題區塊 ---
    c.setFont(font_name, 16)
    c.drawCentredString(PAGE_WIDTH / 2, PAGE_HEIGHT - hval*mm, f"{compname}")
    hval+=10
    c.setFont(font_name, 14)
    c.drawCentredString(PAGE_WIDTH / 2, PAGE_HEIGHT - hval*mm, "會計傳票")
    c.setFont(font_name, 10)
    hval +=9
    c.drawString(15*mm, PAGE_HEIGHT - hval*mm, f"傳票日期：{dodt}")
    c.drawString(160*mm, PAGE_HEIGHT - hval*mm, f"傳票單號：{cpno}")

    # --- 繪製明細表頭 ---
    hval +=9
    y_position = PAGE_HEIGHT - hval*mm
    
    # 畫頂部橫線
    c.setLineWidth(0.5)
    c.line(13*mm, y_position, PAGE_WIDTH - 15*mm, y_position)
    
    y_position -= 6*mm
    # 欄位標題與 X 座標設定
    col_x = {
        'no': 13*mm,
        'acno': 20*mm,
        'acname': 40*mm,
        'remark': 80*mm,
        'debit': 145*mm,
        'credit': 170*mm
    }
    c.drawString(col_x['no'], y_position, "No")
    c.drawString(col_x['acno'], y_position, "科目代碼")
    c.drawString(col_x['acname'], y_position, "科目")
    c.drawString(col_x['remark'], y_position, "摘要")
    c.drawRightString(col_x['debit'] + 20*mm, y_position, "借方金額")
    c.drawRightString(col_x['credit'] + 20*mm, y_position, "貸方金額")
    
    y_position -= 2*mm
    # 畫底部橫線
    c.line(15*mm, y_position, PAGE_WIDTH - 15*mm, y_position)

    # --- 繪製單身明細 ---
    y_position -= 6*mm
    total_debit = 0.0
    total_credit = 0.0

    for item in data_list:
        # 防止內容過長，可視需求加入換頁邏輯 (if y_position < 30*mm: c.showPage() ...)
        c.drawString(col_x['no'], y_position, str(item.get('sortno', '')))
        c.drawString(col_x['acno'], y_position, item.get('acno', ''))
        c.drawString(col_x['acname'], y_position, item.get('acname', ''))
        
        # 摘要可能很長，可以截斷
        remark = item.get('remark', '')[:20] 
        c.drawString(col_x['remark'], y_position, remark)
        
        debit = float(item.get('pdebit', 0))
        credit = float(item.get('pcredit', 0))
        total_debit += debit
        total_credit += credit
        
        # 金額靠右對齊並加上千分位
        c.drawRightString(col_x['debit'] + 20*mm, y_position, f"{debit:,.2f}")
        c.drawRightString(col_x['credit'] + 20*mm, y_position, f"{credit:,.2f}")
        
        y_position -= 6*mm

    # --- 繪製合計區塊 ---
    y_position -= 2*mm
    c.line(15*mm, y_position, PAGE_WIDTH - 15*mm, y_position) # 明細結束線
    
    y_position -= 6*mm
    c.drawString(130*mm, y_position, "合計：")
    c.drawRightString(col_x['debit'] + 20*mm, y_position, f"{total_debit:,.2f}")
    c.drawRightString(col_x['credit'] + 20*mm, y_position, f"{total_credit:,.2f}")

    # --- 繪製頁尾 (簽核欄) ---
    footer_y = 15*mm
    c.drawString(20*mm, footer_y, "審核：___________________")
    c.drawString(100*mm, footer_y, "制單：___________________")

    # 結束繪製並儲存 PDF
    c.showPage()
    c.save()
    
    # 將指標移回開頭，準備回傳
    buffer.seek(0)
    response = HttpResponse(buffer, content_type='application/pdf')
        
    response['Content-Disposition'] = 'inline; filename="cpvoucher.pdf"'
        
    return response


def PickDetail(request):
    if request.method == 'POST':
        tbid = request.POST.get('tbid',None)
        seqno = request.POST.get('seqno',None)       
        
        if tbid==None or tbid=='':
            return JsonResponse('',safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
            
        seqnum = '{' + str(seqno) +'}'
        sql = f"""
            select a.SORTNO,a.ACNO,ACNAME,OSEQNO from aacrptzci aacrptzch a
            left join aacno b on a.acno=b.acno
            where  tbid='{tbid}'
            and oseqno='{seqnum}'
            order by a.sortno
        """
        logging.info(sql)
        tbidlist = model.PickDetail(tbid,seqno)
        logging.info(tbidlist)
        return JsonResponse(tbidlist,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
    else:
        return JsonResponse('',safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')

def Delitem(request):
    # Handle only POST requests
    if request.method == 'POST':
        userno = request.user.username
        comp = request.session['comp']
        cpno = request.POST.get('cpno','')
        if not cpno:
            return JsonResponse({"message": "缺少CPNO參數", "status": "error"}, status=400)
        
        sqllist =[]
        
        mode = request.POST.get('mode','')
        sql = f"""delete from  aaccpp where volno='{comp}' and cpno ='{cpno}'  """
        sqllist.append(sql)
        sql = f"""delete from  aaccpi where volno='{comp}' and cpno ='{cpno}' """
        sqllist.append(sql)
        if sqllist:
            model.execSQLlist(sqllist)
        return JsonResponse({"message": "資料已刪除", "status": "success"})
        # mode = request.POST.get('mode','') # This variable is unused
        
        if not cpno:
            return JsonResponse({"message": "缺少cpno參數", "status": "error"}, status=400)

        try:
            # Use parameterized queries to prevent SQL injection
            sql_del_pp = """DELETE FROM aaccpp WHERE volno=? AND cpno=? AND compid=?"""
            sqllist.append((sql_del_pp, (comp, CPNO, comp)))
            
            sql_del_pi = """DELETE FROM aaccpi WHERE volno=? AND cpno=? AND compid=?"""
            sqllist.append((sql_del_pi, (comp, CPNO, comp)))
            
            model.execSQLlist(sqllist) # Execute the list of parameterized SQL statements
            return JsonResponse({"message": "資料已刪除", "status": "success"})
        except Exception as e:
            logging.error(f"Error deleting item with CPNO: {CPNO}. Error: {e}", exc_info=True)
            return JsonResponse({"message": f"刪除失敗: {str(e)}", "status": "error"}, status=500)
    
    # Return error for unsupported HTTP methods
    return JsonResponse({"message": "不支援的請求方法", "status": "error"}, status=405)

def Saveit(request):
    if request.method == 'POST':
        userno = request.user.username
        comp = request.session['comp']
        sqllist =[]
        obj = json.loads(request.POST['data'])
        mode = request.POST.get('mode','')
        cpno = request.POST.get('cpno','')
        if not cpno:
            return JsonResponse({"message": "缺少CPNO參數", "status": "error"}, status=400)
        cpdate = request.POST.get('cpdate','')
        
        remark = request.POST.get('remark','')
        pdebit = request.POST.get('pdebit','0')
        pcredit = request.POST.get('pcredit','0')
        obj = json.loads(request.POST['data']) 
        if mode=="0":
            sql = f"""insert aaccpp(volno,cpno,doby,dodt,compid,pdebit,pcredit,remark)
             values('{comp}','{cpno}','{userno}','{cpdate}','{comp}',{pdebit},{pcredit},'{remark}') """
            sqllist.append(sql)
        elif mode=="1":
            sql = f"""update aaccpp set doby='{userno}',dodt='{cpdate}',compid='{comp}',pdebit={pdebit},pcredit={pcredit},remark='{remark}' where volno='{comp}' and cpno ='{cpno}' """
            sqllist.append(sql)
        elif mode=="D":
            sql = f"""delete from  aaccpp where volno='{comp}' and cpno ='{cpno}'  """
            sqllist.append(sql)
            sql = f"""delete from  aaccpi where volno='{comp}' and cpno ='{cpno}' """
            sqllist.append(sql)
        logging.info(obj)
        if mode !="D":
            for row in obj:
                sql=""
                dflg = row['MSTATUS']
                acno = row['acno']
                sortno = row['sortno']
                if acno :
                    projectno = row['projectno']
                    remark = row['Remark']
                    dctype = row['dctype']
                    pdebit = row['pdebit']
                    pcredit = row['pcredit']
                    seqno = row['seqno']
                    if (dflg=="N" ): 
                        sql = f"""insert aaccpi(cpno,acno ,createby,compid,pdebit,pcredit,remark,persno,sortno,dctype) 
                    values('{cpno}','{acno}','{userno}','{comp}',{pdebit},{pcredit},'{remark}','{projectno}',{sortno},'{dctype}') """
                    elif (dflg=="U" and acno !=""):
                        sql = f"""update aaccpi set sortno={sortno},dctype='{dctype}',persno='{projectno}',acno='{acno}',remark='{remark}',pdebit={pdebit},pcredit={pcredit},lasteditdt=getdate(),lasteditby='{userno}'
                    where  cpno= '{cpno}' and seqno ='{seqno}' """
                    elif (dflg=="D" ):
                        sql = f"""delete from aaccpi where cpno= '{cpno}' and seqno ='{seqno}' """
                    if sql:
                        sqllist.append(sql)
    
        if sqllist:
            model.execSQLlist(sqllist)
    return JsonResponse({"message": "資料已成功儲存", "status": "success"})
    
def workOrder_s(request):
    if request.POST.get('PN') == None:
        return JsonResponse('', safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')
    wsWP = WS_WorkSheetProduct.WorkSheetProduct()
    wsWP.PN = request.POST.get('PN')
    wsWP.PackageCode = request.POST.get('PackageCode')
    dict_q = wsWP.get_PN()
    return JsonResponse(dict_q, safe=False, json_dumps_params={'ensure_ascii': False}, charset='utf-8')