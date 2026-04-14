from model import base
from DBConnect import DBComector

def produceCode(en,date,status,radio,u1):
    statusSelect = {
        '2': " and SM.IM_SANO1 is not null and SM.IM_SANO1 != '刪除'",
        '3': " and SM.IM_SANO1 is null",
        '4': " and SM.IM_SANO1 = '刪除'",
    }

    radioSelect = {
        '1': f" and CONVERT(varchar(100), SM.PR_DATE, 23) = '{date}'",
        "2": f" and CONVERT(varchar(100), SM.SM_DATE, 23) = '{date}'",
    }

    sql = f"""
        select 
        SM.id,
        SM.SM_DATE,
        SM.PR_NO,
        SM.PR_NAME,
        PR_OKW,
        SM.MADETIME,
        SM.IM_SANO1,
        CONVERT(varchar(100),SM.IM_SAdate2, 120) IM_SAdate2,
        SM.BARCODE,
        SM.SMB02,
        IT_D.ITF02,
        InStock=case when InStock='1' then 'Y' else '' end 
        ,[user]='{u1}'
        from SMbarcode01 SM
        LEFT JOIN ITFILE_D IT_D on SM.SMB01 = IT_D.ITF01 and IT_D.BARCODE = SM.BARCODE
        left join BarCodeInfo B on SM.barcode=B.barcode
        where
        SM.beh_no = '{en}'
    """
    sql += statusSelect.get(status,"")
    sql += radioSelect.get(radio,"")
    sql += " order by SM.PR_NO,SM.MADETIME,SM.id,SM.BARCODE"
    return DBComector.executeQuery('KV', sql)

def NproduceCode(en,date,status,radio):
    statusSelect = {
        '2': " and SM.IM_SANO1 is not null and SM.IM_SANO1 != '刪除'",
        '3': " and SM.IM_SANO1 is null",
        '4': " and SM.IM_SANO1 = '刪除'",
    }

    radioSelect = {
        '1': f" and CONVERT(varchar(100), SM.PR_DATE, 23) = '{date}'",
        "2": f" and CONVERT(varchar(100), SM.SM_DATE, 23) = '{date}'",
    }

    sql = f"""
        select 
        SM.id,
        SM.SM_DATE,
        SM.PR_NO,
        SM.PR_NAME,
        PR_OKW,
        SM.MADETIME,
        SM.IM_SANO1,
        CONVERT(varchar(100),SM.IM_SAdate2, 120) IM_SAdate2,
        SM.BARCODE,
        SM.SMB02,
        IT_D.ITF02,
        InStock=isnull((select top 1 case when InStock='1' then 'Y' else '' end as InStock  from barcodeinfo B where  B.barcode=sm.barcode),''),
        lotno=isnull((select top 1 right(lotno,2) as lotno  from barcodeinfo B where  B.barcode=sm.barcode),'')
        from SMbarcode01 SM
        LEFT JOIN ITFILE_D IT_D on SM.SMB01 = IT_D.ITF01 and IT_D.BARCODE = SM.BARCODE
        where
        SM.beh_no in ('I','N')
    """
    sql += statusSelect.get(status,"")
    sql += radioSelect.get(radio,"")
    sql += " order by SM.PR_NO,SM.MADETIME,SM.id,SM.BARCODE"
    return DBComector.executeQuery('KV', sql)    

def produceList(en,date,status,radio):
    statusSelect = {
        '2': " and SM.IM_SANO1 is not null and SM.IM_SANO1 != '刪除'",
        '3': " and SM.IM_SANO1 is null",
        '4': " and SM.IM_SANO1 = '刪除'",
    }

    radioSelect = {
        '1': f" and CONVERT(varchar(100), SM.PR_DATE, 23) = '{date}'",
        "2": f" and CONVERT(varchar(100), SM.SM_DATE, 23) = '{date}'",
    }

    sql = f"""
        select 
        SM.id,
        SM.SM_DATE,
        SM.PR_NO,
        SM.PR_NAME,
        PR_OKW,
        SM.MADETIME,
        SM.IM_SANO1,
        CONVERT(varchar(100),SM.IM_SAdate2, 120) IM_SAdate2,
        SM.BARCODE,
        SM.SMB02,
        IT_D.ITF02
        from SMbarcode01 SM
        LEFT JOIN ITFILE_D IT_D on SM.SMB01 = IT_D.ITF01 and IT_D.BARCODE = SM.BARCODE
        where
        SM.USERIDS = '{en}'
    """
    sql += statusSelect.get(status,"")
    sql += radioSelect.get(radio,"")
    sql += " order by SM.PR_NO,SM.MADETIME,SM.id,SM.BARCODE"
    return DBComector.executeQuery('KV', sql)