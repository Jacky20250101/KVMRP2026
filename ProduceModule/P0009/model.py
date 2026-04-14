import time, datetime
import logging

from model import base
from DBConnect import DBComector

programName = 'python'
log_filename = 'python-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')


def produceCode(en,date,status,radio):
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
        SM.beh_no = '{en}'
    """
    sql += statusSelect.get(status,"")
    sql += radioSelect.get(radio,"")
    sql += " order by SM.PR_NO,SM.MADETIME,SM.id,SM.BARCODE"
    return DBComector.executeQuery('KV', sql)
    
def produceQuery(en,date,workorder,pn,pname,cerf):
    sql = f"""
        select barcode,im_sano1=isnull(im_sano1,'') into #barcodetemp from [192.168.66.125].kv.dbo.smbarcode01 
        where sm_date >= Convert(datetime,'{date}')-5 
        and beh_no ='{en}' and smb02='A'
        
        select  WorkOrder,Cerf,PN,PName,sum(qty) as qty ,sum(PrintWeight) as weight,sum(stockqty) stockqty,sum(stockweight) as stockweight
        ,PackageCode,sum(Pickpics) as Pickpics,sum(Pickback) as Pickback,sum(DeleteWeight) as DeleteWeight from ( 
        select A.WorkOrder,SFBud03 as Cerf,A.PN,PName , PrintWeight=0,qty=0,
         stockweight=0 ,
        case when B.StockNo>'' then 1 else 0 end as stockqty,A.PackageCode, DeleteWeight=0 
         ,Pickpics=isnull((select count(p.pn) as ct from pickout P with(nolock) where inuser='pickout' and a.barcode=p.barcode ) ,0) 
         ,Pickback=isnull((select count(p.pn) as ct from PickOut_deleted P with(nolock) where inuser='pickout' and a.barcode=p.barcode ) ,0) 
        from WeighRecord A with (nolock) 
        left join EntryStock B with(nolock) on a.barcode=b.barcode  
        left join sfb_file F with(nolock) on f.sfb01 = A.WorkOrder 
        where datediff(day, A.rdt, '{date}') = 0   and A.beh_no ='{en}'
        ) T group by WorkOrder, PN, PName,PackageCode,Cerf 
        IF OBJECT_ID('tempdb..#barcodetemp') IS NOT NULL
        DROP TABLE #barcodetemp 
        
    """
    result = DBComector.executeQuery('WT198', sql)
    logging.info('------------result----------------')
    logging.info(result)
    logging.info('------------result----------------')
     
    return result