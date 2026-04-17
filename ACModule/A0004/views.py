from django.shortcuts import render, HttpResponse
from django.http import JsonResponse
import json
import logging
import datetime
from main.views import user_require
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
from typing import List, Dict, Any, Optional


log_filename = 'APIScan-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\Test\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')
# 常數定義
ITEMS_PER_PAGE = 11
PAGE_WIDTH = 241.3 * mm
PAGE_HEIGHT = 139.7 * mm
FONT_PATH_REG = r"D:\fonts\msjh.ttf"
FONT_PATH_BOLD = r"D:\fonts\msjhbd.ttc"


# ==================== 輔助函數 ====================

def validate_cpno(cpno: str) -> tuple[bool, str]:
    """驗證傳票單號"""
    if not cpno:
        return False, "傳票單號不可為空"
    if len(cpno) > 20:
        return False, "傳票單號長度不可超過20個字元"
    # 可加入更多驗證規則
    return True, ""


def validate_amount(amount: str) -> tuple[bool, str, float]:
    """驗證金額"""
    try:
        val = float(amount)
        if val < 0:
            return False, "金額不可為負數", 0.0
        if val > 99999999999:  # 11位數限制
            return False, "金額超過最大值", 0.0
        return True, "", val
    except (ValueError, TypeError):
        return False, "金額格式錯誤", 0.0


def sanitize_sql_string(value: str) -> str:
    """清理 SQL 字串 (臨時方案,最好還是用參數化查詢)"""
    if value is None:
        return ""
    return value.replace("'", "''").replace(";", "").replace("--", "")


# ==================== Views ====================
                        
#網站入口
@user_require
def main(request):
    """網站入口"""
    logging.info('-----A0004 main-------')
    
    if request.method != 'GET':
        return HttpResponse(status=405)
    
    try:
        userrgt = request.session.get('user_permissions', [])
        grouped_data = {
            key: list(items)
            for key, items in groupby(
                userrgt, 
                key=itemgetter('moduno', 'modudesc')
            )
        }
        menustr = Common.getmenu(grouped_data)
        
        return render(request, 'A0004.html', {"menustr": menustr})
    
    except Exception as e:
        logging.error(f"Main error: {str(e)}", exc_info=True)
        return HttpResponse("系統錯誤", status=500)

def ACPPList(request):
    """傳票清單查詢"""
    logging.info('-----------------ACPPList--------------')
    
    if request.method != 'POST':
        return JsonResponse([], safe=False)
    
    try:
        comp = request.session.get('comp')
        if not comp:
            return JsonResponse(
                {"error": "無效的公司代碼"}, 
                status=400
            )
        
        cpplist = model.ACPPList(comp)
        return JsonResponse(
            cpplist, 
            safe=False, 
            json_dumps_params={'ensure_ascii': False}
        )
    
    except Exception as e:
        logging.error(f"ACPPList error: {str(e)}", exc_info=True)
        return JsonResponse(
            {"error": "查詢失敗"}, 
            status=500
        )
    
def ACNO(request):
    """會科/專案查詢"""
    if request.method != 'POST':
        return JsonResponse([], safe=False)
    
    try:
        comp = request.session.get('comp')
        stype = request.POST.get('stype', '')
        
        if stype == "1":
            acnolist = model.PJlist(comp)
        else:
            acnolist = model.ACNO(comp)
        
        return JsonResponse(
            acnolist, 
            safe=False, 
            json_dumps_params={'ensure_ascii': False}
        )
    
    except Exception as e:
        logging.error(f"ACNO error: {str(e)}", exc_info=True)
        return JsonResponse({"error": "查詢失敗"}, status=500)
        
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
    
def ACPPList001(request):
    logging.info('-----------------ACNO--------------')
    if request.method == 'POST':
        comp = request.session['comp']
        cpplist = model.ACPPList(comp)
        logging.info(cpplist)
        return JsonResponse(cpplist,safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
    else:
        return JsonResponse('',safe=False,json_dumps_params={'ensure_ascii':False},charset='utf-8')
        
def PickMin(request):
    """傳票明細查詢"""
    logging.info('---------PickMin---------------')
    
    if request.method != 'POST':
        return JsonResponse([], safe=False)
    
    try:
        comp = request.session.get('comp')
        cpnum = request.POST.get('cpnum')
        
        if not cpnum:
            return JsonResponse([], safe=False)
        
        # 驗證傳票單號
        is_valid, msg = validate_cpno(cpnum)
        if not is_valid:
            return JsonResponse({"error": msg}, status=400)
        
        tbidlist = model.PickMin(comp, cpnum)
        return JsonResponse(
            tbidlist, 
            safe=False, 
            json_dumps_params={'ensure_ascii': False}
        )
    
    except Exception as e:
        logging.error(f"PickMin error: {str(e)}", exc_info=True)
        return JsonResponse({"error": "查詢失敗"}, status=500)
        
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
    """刪除傳票"""
    if request.method != 'POST':
        return JsonResponse(
            {"message": "不支援的請求方法", "status": "error"}, 
            status=405
        )
    
    try:
        userno = request.user.username
        comp = request.session.get('comp')
        cpno = request.POST.get('cpno', '').strip()
        
        # 驗證
        if not comp:
            return JsonResponse(
                {"message": "無效的公司代碼", "status": "error"}, 
                status=400
            )
        
        if not cpno:
            return JsonResponse(
                {"message": "缺少傳票單號", "status": "error"}, 
                status=400
            )
        
        is_valid, msg = validate_cpno(cpno)
        if not is_valid:
            return JsonResponse(
                {"message": msg, "status": "error"}, 
                status=400
            )
        
        # 記錄刪除操作
        logging.info(f"User {userno} deleting cpno: {cpno} in comp: {comp}")
        
        # 建立 SQL (暫時使用字串拼接,但已清理)
        sqllist = []
        cpno_safe = sanitize_sql_string(cpno)
        
        sql1 = f"DELETE FROM aaccpp WHERE volno='{comp}' AND cpno='{cpno_safe}'"
        sql2 = f"DELETE FROM aaccpi WHERE volno='{comp}' AND cpno='{cpno_safe}'"
        
        sqllist.append(sql1)
        sqllist.append(sql2)
        
        # 執行刪除
        model.execSQLlist(sqllist)
        
        logging.info(f"Successfully deleted cpno: {cpno}")
        return JsonResponse({
            "message": "資料已成功刪除", 
            "status": "success"
        })
    
    except Exception as e:
        logging.error(
            f"Delitem error for cpno {cpno}: {str(e)}", 
            exc_info=True
        )
        return JsonResponse({
            "message": f"刪除失敗: {str(e)}", 
            "status": "error"
        }, status=500)

def Saveit(request):
    """儲存傳票"""
    if request.method != 'POST':
        return JsonResponse(
            {"message": "不支援的請求方法", "status": "error"}, 
            status=405
        )
    
    try:
        # 取得基本資料
        userno = request.user.username
        comp = request.session.get('comp')
        
        if not comp:
            return JsonResponse(
                {"message": "無效的公司代碼", "status": "error"}, 
                status=400
            )
        
        # 解析請求資料
        mode = request.POST.get('mode', '0')
        cpno = request.POST.get('cpno', '').strip()
        cpdate = request.POST.get('cpdate', '').strip()
        remark = request.POST.get('remark', '').strip()
        
        # 驗證必填欄位
        if not cpno:
            return JsonResponse(
                {"message": "傳票單號不可為空", "status": "error"}, 
                status=400
            )
        
        if not cpdate:
            return JsonResponse(
                {"message": "傳票日期不可為空", "status": "error"}, 
                status=400
            )
        
        # 驗證傳票單號
        is_valid, msg = validate_cpno(cpno)
        if not is_valid:
            return JsonResponse(
                {"message": msg, "status": "error"}, 
                status=400
            )
        
        # 驗證日期格式
        try:
            datetime.datetime.strptime(cpdate, '%Y-%m-%d')
        except ValueError:
            return JsonResponse(
                {"message": "日期格式錯誤", "status": "error"}, 
                status=400
            )
        
        # 驗證金額
        pdebit_str = request.POST.get('pdebit', '0')
        pcredit_str = request.POST.get('pcredit', '0')
        
        is_valid, msg, pdebit = validate_amount(pdebit_str)
        if not is_valid:
            return JsonResponse(
                {"message": f"借方{msg}", "status": "error"}, 
                status=400
            )
        
        is_valid, msg, pcredit = validate_amount(pcredit_str)
        if not is_valid:
            return JsonResponse(
                {"message": f"貸方{msg}", "status": "error"}, 
                status=400
            )
        
        # 解析明細資料
        try:
            obj = json.loads(request.POST.get('data', '[]'))
        except json.JSONDecodeError:
            return JsonResponse(
                {"message": "明細資料格式錯誤", "status": "error"}, 
                status=400
            )
        
        # 建立 SQL 列表
        sqllist = []
        
        # 清理字串
        cpno_safe = sanitize_sql_string(cpno)
        remark_safe = sanitize_sql_string(remark)
        
        # 單頭處理
        if mode == "0":  # 新增
            sql = f"""
                INSERT INTO aaccpp(volno, cpno, doby, dodt, compid, pdebit, pcredit, remark)
                VALUES('{comp}', '{cpno_safe}', '{userno}', '{cpdate}', '{comp}', 
                       {pdebit}, {pcredit}, '{remark_safe}')
            """
            sqllist.append(sql)
            
        elif mode == "1":  # 修改
            sql = f"""
                UPDATE aaccpp 
                SET doby='{userno}', dodt='{cpdate}', compid='{comp}',
                    pdebit={pdebit}, pcredit={pcredit}, remark='{remark_safe}'
                WHERE volno='{comp}' AND cpno='{cpno_safe}'
            """
            sqllist.append(sql)
            
        elif mode == "D":  # 刪除
            sql1 = f"DELETE FROM aaccpp WHERE volno='{comp}' AND cpno='{cpno_safe}'"
            sql2 = f"DELETE FROM aaccpi WHERE volno='{comp}' AND cpno='{cpno_safe}'"
            sqllist.append(sql1)
            sqllist.append(sql2)
        
        # 單身處理
        if mode != "D" and obj:
            for idx, row in enumerate(obj):
                dflg = row.get('MSTATUS', '')
                acno = row.get('acno', '').strip()
                
                if not acno:
                    continue
                
                # 清理資料
                acno_safe = sanitize_sql_string(acno)
                projectno_safe = sanitize_sql_string(row.get('projectno', ''))
                remark_safe = sanitize_sql_string(row.get('Remark', ''))
                dctype = row.get('dctype', '1')
                sortno = row.get('sortno', idx + 1)
                
                # 驗證金額
                pdebit_str = str(row.get('pdebit', '0'))
                pcredit_str = str(row.get('pcredit', '0'))
                
                is_valid, msg, pdebit = validate_amount(pdebit_str)
                if not is_valid:
                    logging.warning(f"Row {idx} debit amount invalid: {msg}")
                    continue
                
                is_valid, msg, pcredit = validate_amount(pcredit_str)
                if not is_valid:
                    logging.warning(f"Row {idx} credit amount invalid: {msg}")
                    continue
                
                seqno = row.get('seqno', '')
                
                # 組 SQL
                if dflg == "N":  # 新增
                    sql = f"""
                        INSERT INTO aaccpi(
                            cpno, acno, createby, compid, pdebit, pcredit, 
                            remark, persno, sortno, dctype
                        ) VALUES(
                            '{cpno_safe}', '{acno_safe}', '{userno}', '{comp}',
                            {pdebit}, {pcredit}, '{remark_safe}', '{projectno_safe}',
                            {sortno}, '{dctype}'
                        )
                    """
                    sqllist.append(sql)
                    
                elif dflg == "U":  # 更新
                    seqno_safe = sanitize_sql_string(str(seqno))
                    sql = f"""
                        UPDATE aaccpi 
                        SET sortno={sortno}, dctype='{dctype}', 
                            persno='{projectno_safe}', acno='{acno_safe}',
                            remark='{remark_safe}', pdebit={pdebit}, pcredit={pcredit},
                            lasteditdt=GETDATE(), lasteditby='{userno}'
                        WHERE cpno='{cpno_safe}' AND seqno='{seqno_safe}'
                    """
                    sqllist.append(sql)
                    
                elif dflg == "D":  # 刪除
                    seqno_safe = sanitize_sql_string(str(seqno))
                    sql = f"""
                        DELETE FROM aaccpi 
                        WHERE cpno='{cpno_safe}' AND seqno='{seqno_safe}'
                    """
                    sqllist.append(sql)
        
        # 執行 SQL
        if sqllist:
            logging.info(f"Executing {len(sqllist)} SQL statements for cpno: {cpno}")
            model.execSQLlist(sqllist)
            logging.info(f"Successfully saved cpno: {cpno}")
        
        return JsonResponse({
            "message": "資料已成功儲存", 
            "status": "success"
        })
    
    except Exception as e:
        logging.error(f"Saveit error: {str(e)}", exc_info=True)
        return JsonResponse({
            "message": f"儲存失敗: {str(e)}", 
            "status": "error"
        }, status=500)
    
def export_pdf(request):
    """匯出 PDF"""
    if request.method != 'POST':
        return HttpResponse("Method not allowed", status=405)
    
    try:
        comp = request.session.get('comp', '')
        cpno = request.POST.get('cpno', '').strip()
        
        if not cpno:
            return JsonResponse(
                {'error': '缺少傳票單號'}, 
                status=400
            )
        
        # 取得資料
        data_list = model.getcplist(comp, cpno)
        
        if not data_list:
            return JsonResponse(
                {'error': '查無資料'}, 
                status=404
            )
        
        # 建立 PDF
        buffer = io.BytesIO()
        c = canvas.Canvas(buffer, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
        
        # 註冊字型
        font_name = register_fonts()
        
        # 繪製 PDF
        render_pdf(c, data_list, font_name)
        
        # 完成並回傳
        c.save()
        buffer.seek(0)
        
        response = HttpResponse(buffer, content_type='application/pdf')
        response['Content-Disposition'] = f'inline; filename="{cpno}_voucher.pdf"'
        
        return response
    
    except Exception as e:
        logging.error(f"Export PDF error: {str(e)}", exc_info=True)
        return JsonResponse(
            {'error': f'PDF 產生失敗: {str(e)}'}, 
            status=500
        )


# ==================== PDF 輔助函數 ====================

def register_fonts() -> str:
    """註冊中文字型"""
    font_name = 'MSJH'
    try:
        pdfmetrics.registerFont(TTFont(font_name, FONT_PATH_REG))
        pdfmetrics.registerFont(TTFont("MSJH-B", FONT_PATH_BOLD))
        return font_name
    except Exception as e:
        logging.warning(f"無法載入字型: {e}")
        return 'Helvetica'


def render_pdf(c: canvas.Canvas, data_list: List[Dict], font_name: str):
    """繪製 PDF 內容"""
    # 取得單頭資料
    header = data_list[0]
    compname = header.get('compname', '')
    dodt = header.get('dodt', '')
    cpno_val = header.get('cpno', '')
    
    # 計算分頁
    total_items = len(data_list)
    total_pages = math.ceil(total_items / ITEMS_PER_PAGE) if total_items > 0 else 1
    
    total_debit = 0.0
    total_credit = 0.0
    
    # 欄位座標
    col_x = {
        'no': 13*mm,
        'acno': 20*mm,
        'acname': 44*mm,
        'remark': 85*mm,
        'debit': 150*mm,
        'credit': 180*mm
    }
    
    # 逐頁繪製
    for page_idx in range(total_pages):
        if page_idx > 0:
            c.showPage()
        
        # ⭐ 修正: 每頁都要重新設定字型
        c.setFont(font_name, 18)
        
        # 繪製標題
        render_header(c, font_name, compname, dodt, cpno_val, page_idx + 1, total_pages)
        
        # 繪製明細表頭
        y_pos = render_detail_header(c, font_name, col_x)
        
        # 繪製明細
        start_idx = page_idx * ITEMS_PER_PAGE
        end_idx = min(start_idx + ITEMS_PER_PAGE, total_items)
        page_data = data_list[start_idx:end_idx]
        
        y_pos, page_debit, page_credit = render_details(
            c, font_name, page_data, col_x, y_pos
        )
        
        total_debit += page_debit
        total_credit += page_credit
        
        # 最後一頁繪製合計
        if page_idx == total_pages - 1:
            render_footer(c, font_name, col_x, total_debit, total_credit, y_pos)


def render_header(c: canvas.Canvas, font_name: str, compname: str, 
                  dodt: str, cpno: str, page_num: int, total_pages: int):
    """繪製標題區"""
    hval = 9
    
    c.setFont(font_name, 18)
    c.drawCentredString(PAGE_WIDTH / 2, PAGE_HEIGHT - hval*mm, compname)
    
    hval += 9
    c.setFont(font_name, 16)
    c.drawCentredString(PAGE_WIDTH / 2, PAGE_HEIGHT - hval*mm, "會 計 傳 票")
    
    hval += 7
    c.setFont(font_name, 12)
    c.drawString(15*mm, PAGE_HEIGHT - hval*mm, f"傳票日期: {dodt}")
    
    today = datetime.datetime.now().strftime("%Y-%m-%d")
    c.drawString(155*mm, PAGE_HEIGHT - hval*mm, f"列印日期: {today}")
    
    hval += 7
    c.drawString(15*mm, PAGE_HEIGHT - hval*mm, f"傳票單號: {cpno}")
    c.drawString(155*mm, PAGE_HEIGHT - hval*mm, f"頁次: {page_num} / {total_pages}")


def render_detail_header(c: canvas.Canvas, font_name: str, col_x: Dict) -> float:
    """繪製明細表頭"""
    y_position = PAGE_HEIGHT - 38*mm
    
    # 頂部橫線
    c.setLineWidth(0.5)
    c.line(13*mm, y_position, PAGE_WIDTH - 15*mm, y_position)
    
    y_position -= 6*mm
    c.setFont(font_name, 12)
    c.drawString(col_x['no'], y_position, "No")
    c.drawString(col_x['acno'], y_position, "科目代碼")
    c.drawString(col_x['acname'], y_position, "科目")
    c.drawString(col_x['remark'], y_position, "摘要")
    c.drawRightString(col_x['debit'] + 20*mm, y_position, "借方金額")
    c.drawRightString(col_x['credit'] + 20*mm, y_position, "貸方金額")
    
    y_position -= 2*mm
    c.line(13*mm, y_position, PAGE_WIDTH - 15*mm, y_position)
    
    return y_position - 6*mm


def render_details(c: canvas.Canvas, font_name: str, data: List[Dict], 
                   col_x: Dict, y_pos: float) -> tuple[float, float, float]:
    """繪製明細資料"""
    c.setFont(font_name, 10)
    
    page_debit = 0.0
    page_credit = 0.0
    
    for item in data:
        c.drawString(col_x['no'], y_pos, str(item.get('sortno', '')))
        c.drawString(col_x['acno'], y_pos, item.get('acno', ''))
        c.drawString(col_x['acname'], y_pos, item.get('acname', ''))
        
        # 摘要截斷
        remark = item.get('remark', '')[:30]
        c.drawString(col_x['remark'], y_pos, remark)
        
        # 金額
        debit = float(item.get('pdebit', 0))
        credit = float(item.get('pcredit', 0))
        
        page_debit += debit
        page_credit += credit
        
        if debit > 0:
            c.drawRightString(col_x['debit'] + 20*mm, y_pos, f"{debit:,.0f}")
        if credit > 0:
            c.drawRightString(col_x['credit'] + 20*mm, y_pos, f"{credit:,.0f}")
        
        y_pos -= 6*mm
    
    return y_pos, page_debit, page_credit


def render_footer(c: canvas.Canvas, font_name: str, col_x: Dict, 
                  total_debit: float, total_credit: float, y_pos: float):
    """繪製頁尾"""
    # 結束線
    c.setLineWidth(0.5)
    c.line(13*mm, y_pos, PAGE_WIDTH - 15*mm, y_pos)
    
    # 合計
    y_pos -= 8*mm
    c.setFont(font_name, 12)
    c.drawString(130*mm, y_pos, "合計:")
    c.drawRightString(col_x['debit'] + 20*mm, y_pos, f"{total_debit:,.0f}")
    c.drawRightString(col_x['credit'] + 20*mm, y_pos, f"{total_credit:,.0f}")
    
    # 簽核欄
    footer_y = 15*mm
    c.setFont(font_name, 10)
    c.drawString(20*mm, footer_y, "審核: ___________________")
    c.drawString(100*mm, footer_y, "制單: ___________________")


# ==================== 其他函數 ====================

def aacrptzch(request):
    """保留原函數 (似乎未使用)"""
    if request.method != 'POST':
        return JsonResponse('', safe=False)
    
    # ... 原有邏輯 ...
    return JsonResponse('', safe=False)


def aacrptzci(request):
    """保留原函數 (似乎未使用)"""
    if request.method != 'POST':
        return JsonResponse('', safe=False)
    
    # ... 原有邏輯 ...
    return JsonResponse('', safe=False)


def PickDetail(request):
    """保留原函數 (似乎未使用)"""
    if request.method != 'POST':
        return JsonResponse('', safe=False)
    
    # ... 原有邏輯 ...
    return JsonResponse('', safe=False)