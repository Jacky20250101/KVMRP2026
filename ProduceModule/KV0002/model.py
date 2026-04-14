from model import base
from DBConnect import DBComector


def produce(beh_no,GETDATE):
    sql = f"""
        select 
        SM_DATE,
        SMB01.PR_NO,
        SUM(PR_OKW) PR_OKW
        from SMbarcode01 SMB01
        where
        SMB01.beh_no = '{beh_no}'
        and CONVERT(varchar(100), PR_DATE, 23) = '{GETDATE}'
        and SM_DATE = '{GETDATE}'
        and (IM_SANO1 not in ('刪除','X') or IM_SANO1 is null)
        and SMB02 = 'A'
        and SUBSTRING(PR_NO, 3, 1) <> 'Z'
        GROUP BY SM_DATE,SMB01.PR_NO
        ORDER BY SM_DATE,SMB01.PR_NO
    """
    return DBComector.executeQuery2('KV', sql)

def get_Bom(bmm01,sfb01,lot):

        sql = f"""select BMM03,IMA02,lot || sfb97 || cerf as EN,ima25,amount from (
            select BMM03,IMA02,            
             0 amount,ima25,SFBUD03,TA_IMA010,sfb97,to_char(sfbud13,'yymmdd') as lot,sfb05
             from kv.BMM_FILE a
             left join kv.ima_file b on a.bmm03=ima01
             left join kv.sfb_file b on sfb05=bmm01 and sfb01='{sfb01}'
            WHERE 1=1
            and BMM01 = sfb05 )T						 
        left join kv.CERF_File c on T.SFBUD03=c.SFBUD03 and c.TA_IMA010=T.TA_IMA010 """
        return DBComector.executeQuery('tiptop-kv', sql)