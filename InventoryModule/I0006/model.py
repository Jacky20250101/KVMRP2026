from model import base
from DBConnect import DBComector

def pickdata(en,date,status):
    sql = f"""
        select 
        ITF.ISEQ,ITF.NDATE,ITF.DOCNO,ITF.BARCODE,ITF.IM_SANO1,
        PF02,SM.PR_NAME,SM.PR_WEIGHT,SM.PR_WATER,SM.PR_OKW,ITF.ITF03,
        case 
        when ITF.STATUS = 'E' THEN '確認'
        when ITF.STATUS = 'N' THEN '未確認'
        end STATUS,
        case 
        when ITF.IS_DEL = 0 THEN ''
        WHEN ITF.IS_DEL = 1 THEN '刪除'
        end IS_DEL
        from ITFILE_D ITF
        LEFT JOIN ZUSER on ITF.CR_USERNO = USERNO
        LEFT JOIN PickForm on ITF.DOC_TYPE = PF01
        LEFT JOIN SMbarcode01 SM ON ITF.BARCODE = SM.BARCODE and SM.SMB02 = 'A' and sm.beh_no not in ('F')
        where
        convert(date,NDATE,23) = '{date}'
        and ZUSER.FACTORY_NO = '{en}'
        and ITF.STATUS like '{status}'
        AND FUNC = 'A'
        
        ORDER BY PF02,ITF.DOCNO,ITF.BARCODE
    """
    return DBComector.executeQuery('KV', sql)
    
def Ypickdata(en,date,status):
    sql = f"""
        select 
        ITF.ISEQ,ITF.NDATE,ITF.DOCNO,ITF.BARCODE,ITF.IM_SANO1,
        PF02,SM.PR_NAME,SM.PR_WEIGHT,SM.PR_WATER,SM.PR_OKW,ITF.ITF03,
        case 
        when ITF.STATUS = 'E' THEN '確認'
        when ITF.STATUS = 'N' THEN '未確認'
        end STATUS,
        case 
        when ITF.IS_DEL = 0 THEN ''
        WHEN ITF.IS_DEL = 1 THEN '刪除'
        end IS_DEL
        from ITFILE_D ITF
        LEFT JOIN ZUSER on ITF.CR_USERNO = USERNO
        LEFT JOIN PickForm on ITF.DOC_TYPE = PF01
        LEFT JOIN ITFILE_M M on itf.iseq = m.iseq
        LEFT JOIN SMbarcode01 SM ON ITF.BARCODE = SM.BARCODE and SM.SMB02 = 'A' and sm.beh_no not in ('F')
        where
        convert(date,NDATE,23) = '{date}'
        and m.FACTORY_NO = '{en}'
        and ITF.STATUS like '{status}'
        AND FUNC = 'A'
        
        ORDER BY PF02,ITF.DOCNO,ITF.BARCODE
    """
    return DBComector.executeQuery('KV', sql)


def Pick_De(ISEQ,BARCODE):
    sql = f"""
        UPDATE ITFILE_D set STATUS = 'E', IS_DEL = '1'
        where
        ISEQ = '{ISEQ}'
        and BARCODE = '{BARCODE}'
        and STATUS = 'N'
        and IS_DEL = 0
    """
    DBComector.executeSQL('KV', sql)