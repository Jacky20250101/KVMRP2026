from model import base
from DBConnect import DBComector
import datetime,logging
log_filename = 'APIScan-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\python\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')

class SMbarcode():
    def __init__(self):
        self.SM_DATE = str()
        self.PR_NO = str()
        self.BARCODE = str()
        self.PR_OKW = str()
        self.beh_no = str()
        self.PR_SIZE = str()
        self.IM_SANO01 = str()
        self.IM_SAdate = str()
        self.id = str()
        self.SMB01 = str()
        self.SMB02 = str()
        self.SMB03 = str()
        self.SMB04 = str()
        self.GETDATE = str()
        self.status = str()

    def getbarce(self):
        sql = """
            select SM_DATE,PR_NO,BARCODE,PR_OKW,beh_no from SMbarcode01 where SM_DATE = '{SM_DATE}'
        """.format(**self.__dict__)
        return DBComector.executeQuery('KV', sql)

    def creat(self):
        sql = """
            insert into SMbarcode01 
            (SM_DATE,PR_NO,BARCODE,PR_OKW,beh_no) 
            Values 
            ('{SM_DATE}','{PR_NO}','{BARCODE}','{PR_OKW}','{beh_no}')
        """.format(**self.__dict__)
        # print(sql)
        DBComector.executeSQL('KV-172', sql)

    def warehose(self):
        beh= ""
        if self.beh_no=="N" or self.beh_no=="I":
            beh= """ 'N','I' """
        else:
            beh= """ '{beh_no}' """
        sql = f"""
            SELECT
            ROW_NUMBER() OVER(ORDER BY PR_NO,SM_DATE,PR_NAME,PR_SIZE) AS ID, 
            CONVERT(varchar(100), SM_DATE, 23) SM_DATE,PR_NO,PR_NAME,PR_SIZE,cast(count(BARCODE) as decimal(10,0)) countBARCODE 
            ,a.beh_no
            FROM SMbarcode01 a
            WHERE 
            isnull(a.IM_SANO1,'')=''
            AND a.beh_no in ({beh})
            GROUP BY SM_DATE,PR_NO,PR_NAME,PR_SIZE,a.beh_no ORDER BY PR_NO,SM_DATE,PR_NAME,PR_SIZE  
        """.format(**self.__dict__)
        return DBComector.executeQuery('KV', sql)

    def warehose_s(self):
            
        sql = """
            SELECT
            id, 
            PR_NO,PR_NAME,BARCODE
            FROM SMbarcode01 
            WHERE 
            isnull(IM_SANO1,'')=''
            AND SMbarcode01.beh_no in ({beh_no}) 
            AND SM_DATE = '{SM_DATE}' 
            AND PR_NO = '{PR_NO}' 
            AND PR_SIZE = '{PR_SIZE}'
        """.format(**self.__dict__)
        return DBComector.executeQuery('KV', sql)

    def warehoseRevision(self):
        sql = """
            UPDATE smbarcode01 SET IM_SANO1 = '{IM_SANO1}',im_sadate = GETDATE(),SMB01 = '{SMB01}',IM_SAdate2 = GETDATE()
            where isnull(IM_SANO1,'')=''
            AND SM_DATE = '{SM_DATE}' 
            AND PR_NO = '{PR_NO}' 
            AND PR_SIZE = '{PR_SIZE}' 
            AND beh_no = '{beh_no}' 
        """.format(**self.__dict__)
        DBComector.executeSQL('KV', sql)

    def warehoseRevision_s(self):
        sql = """
            UPDATE smbarcode01 SET IM_SANO1 = '{IM_SANO1}',im_sadate = GETDATE(),SMB01 = '{SMB01}',IM_SAdate2 = GETDATE()
            where IM_SANO1 is null 
            AND id = '{id}' 
        """.format(**self.__dict__)
        DBComector.executeSQL('KV', sql)

    def produce(self):
        
        if self.beh_no=="N" or self.beh_no=="I":
            self.beh_no = "'N','I'"
        else:
            self.beh_no = "'"+ self.beh_no + "'"
        self.SMB04=""
        if self.status =="2":
            self.SMB04 = " and smb01.USERIDS in ('C06','CD6','N06','ND6') "
        sql = """
            select 
            ROW_NUMBER() OVER(ORDER BY SM_DATE,SMB01.PR_NO,PR_SIZE) AS id,
            SM_DATE,SMB01.PR_NO,SMB01.PR_NAME,PR_SIZE,
            count(BARCODE) countBARCODE,SUM(PR_OKW) PR_OKW,CAR_NO,
            sum(CASE WHEN PR_PACKmany is null THEN 0 ELSE PR_PACKmany END) PR_PACKmany
            from SMbarcode01 SMB01
            LEFT JOIN PDPROD ON PDPROD.beh_no = 'all' and PDPROD.PR_NO = SMB01.PR_NO and PDPROD.PR_CLASS = '半製品' and PDPROD.MADEclass = '主產品'
            where
            SMB01.beh_no in ({beh_no})
            and PR_DATE = '{GETDATE}'
            --and SM_DATE = '{GETDATE}'
            and (IM_SANO1 not in ('刪除','X') or IM_SANO1 is null)
            and (SMB02 = 'A' or (SM_no='IMM' and smb02='B'))
            {SMB04}
            and smb01.barcode not in
            (select barcode from barcodeinfo  where CreateBy ='Rework' and CreateDate >=getdate-200)
            and isnull(at_link,'') not like 'FM%'
            and isnull(at_link,'') not like 'FS%'
            GROUP BY SM_DATE,SMB01.PR_NO,SMB01.PR_NAME,PR_SIZE,CAR_NO
            ORDER BY SM_DATE,SMB01.PR_NO,PR_SIZE
        """.format(**self.__dict__)
        return DBComector.executeQuery('KV', sql)
    def produceDong(self):
        sql = """
            select 
            ROW_NUMBER() OVER(ORDER BY SM_DATE,SMB01.PR_NO,PR_SIZE) AS id,
            SM_DATE,SMB01.PR_NO,SMB01.PR_NAME,PR_SIZE,
            count(BARCODE) countBARCODE,SUM(PR_OKW) PR_OKW,CAR_NO,
            sum(CASE WHEN PR_PACKmany is null THEN 0 ELSE PR_PACKmany END) PR_PACKmany
            from SMbarcode01 SMB01
            LEFT JOIN PDPROD ON PDPROD.beh_no = 'all' and PDPROD.PR_NO = SMB01.PR_NO and PDPROD.PR_CLASS = '半製品' and PDPROD.MADEclass = '主產品'
            where
            SMB01.beh_no = '{beh_no}'
            and  PR_DATE = '{GETDATE}'
            --and SM_DATE LIKE (case when '{status}' = '1' then '%' else '{GETDATE}' end)
            and (IM_SANO1 not in ('刪除','X') or IM_SANO1 is null)
            and smb01.barcode not in
            (select barcode from barcodeinfo  where CreateBy ='Rework' and CreateDate >=getdate-200)
            GROUP BY SM_DATE,SMB01.PR_NO,SMB01.PR_NAME,PR_SIZE,CAR_NO
            ORDER BY SM_DATE,SMB01.PR_NO,PR_SIZE
        """.format(**self.__dict__)
        return DBComector.executeQuery('KV', sql)
        
    def produceFS(self):
        sql = """
            select 
            ROW_NUMBER() OVER(ORDER BY SM_DATE,SMB01.PR_NO,PR_SIZE) AS id,
            SM_DATE,SMB01.PR_NO,SMB01.PR_NAME,PR_SIZE,
            count(BARCODE) countBARCODE,SUM(PR_OKW) PR_OKW,CAR_NO,
            sum(CASE WHEN PR_PACKmany is null THEN 0 ELSE PR_PACKmany END) PR_PACKmany
            from SMbarcode01 SMB01
            LEFT JOIN PDPROD ON PDPROD.beh_no = 'all' and PDPROD.PR_NO = SMB01.PR_NO and PDPROD.PR_CLASS = '半製品' and PDPROD.MADEclass = '主產品'
            where
            SMB01.beh_no = '{beh_no}'
            and  PR_DATE = '{GETDATE}'
            --and SM_DATE LIKE (case when '{status}' = '1' then '%' else '{GETDATE}' end)
            and isnull(IM_SANO1,'') not in ('刪除','X')
            and SMB02 = 'A'
            
            GROUP BY SM_DATE,SMB01.PR_NO,SMB01.PR_NAME,PR_SIZE,CAR_NO
            ORDER BY SM_DATE,SMB01.PR_NO,PR_SIZE
        """.format(**self.__dict__)
        return DBComector.executeQuery('KVFS', sql)
    def Nproduce(self):
        sql = """
            select 
            ROW_NUMBER() OVER(ORDER BY SM_DATE,SMB01.PR_NO,PR_SIZE) AS id,
            SM_DATE,SMB01.PR_NO,SMB01.PR_NAME,PR_SIZE,
            count(BARCODE) countBARCODE,SUM(PR_OKW) PR_OKW,
            sum(CASE WHEN PR_PACKmany is null THEN 0 ELSE PR_PACKmany END) PR_PACKmany
            from SMbarcode01 SMB01
            LEFT JOIN PDPROD ON PDPROD.beh_no = 'all' and PDPROD.PR_NO = SMB01.PR_NO and PDPROD.PR_CLASS = '半製品' and PDPROD.MADEclass = '主產品'
            where
            SMB01.beh_no in ('I','N')
            and CONVERT(varchar(100), PR_DATE, 23) = '{GETDATE}'
            and SM_DATE LIKE (case when '{status}' = '1' then '%' else '{GETDATE}' end)
            and (IM_SANO1 not in ('刪除','X') or IM_SANO1 is null)
            and SMB02 = 'A'
            and smb01.barcode not in
            (select barcode from barcodeinfo  where CreateBy ='Rework' and CreateDate >=getdate-200)
            GROUP BY SM_DATE,SMB01.PR_NO,SMB01.PR_NAME,PR_SIZE
            ORDER BY SM_DATE,SMB01.PR_NO,PR_SIZE
        """.format(**self.__dict__)
        return DBComector.executeQuery('KV', sql)
        
    def producelist(self):
        sql = """
            select 
            ROW_NUMBER() OVER(ORDER BY SM_DATE,SMB01.PR_NO,PR_SIZE) AS id,
            SM_DATE,SMB01.PR_NO,SMB01.PR_NAME,PR_SIZE,
            count(BARCODE) countBARCODE,SUM(PR_OKW) PR_OKW,
            sum(CASE WHEN PR_PACKmany is null THEN 0 ELSE PR_PACKmany END) PR_PACKmany
            from SMbarcode01 SMB01
            LEFT JOIN PDPROD ON PDPROD.beh_no = 'all' and PDPROD.PR_NO = SMB01.PR_NO and PDPROD.PR_CLASS = '半製品' and PDPROD.MADEclass = '主產品'
            where
            SMB01.USERIDS = '{beh_no}'
            and CONVERT(varchar(100), PR_DATE, 23) = '{GETDATE}'
            and SM_DATE LIKE (case when '{status}' = '1' then '%' else '{GETDATE}' end)
            and (IM_SANO1 not in ('刪除','X') or IM_SANO1 is null)
            and SMB02 = 'A'
            GROUP BY SM_DATE,SMB01.PR_NO,SMB01.PR_NAME,PR_SIZE
            ORDER BY SM_DATE,SMB01.PR_NO,PR_SIZE
        """.format(**self.__dict__)
        return DBComector.executeQuery('KV', sql)

    def producsel(self):
        self.SMB04 = "'"+ self.beh_no + "'"
        if self.beh_no=="N" or self.beh_no=="I":
            self.SMB04 = "'N','I'"
            
        sql = """
            select SM_DATE,PR_NO,PR_NAME,BARCODE,PR_WEIGHT,PR_OKW,id from SMbarcode01
            where beh_no in ({SMB04})
            and IM_SANO1 is null
            ORDER BY SM_DATE,PR_NO
        """.format(**self.__dict__)
        return DBComector.executeQuery('KV', sql)

    def producdel(self):
        sql = """
            UPDATE smbarcode01 SET IM_SANO1 = '{IM_SANO1}',im_sadate = GETDATE(),SMB01 = '{SMB01}',SMB03 = '{SMB03}',IM_SAdate2 = GETDATE()
            where IM_SANO1 is null 
            AND id = '{id}'
        """.format(**self.__dict__)
        DBComector.executeSQL('KV', sql)
        
    def BarCodedel(self):
        sql = """
            UPDATE Top (1) WTQuery.dbo.WeighRecord2024 SET Status = '1',InWHno='刪除',updateTime = GETDATE()
            where BARCODE  = '{BARCODE}'
            UPDATE Top (1) WT.dbo.WeighRecord SET Status = '1',InWHno='刪除',updateTime = GETDATE()
            where BARCODE  = '{BARCODE}'
        """.format(**self.__dict__)
        DBComector.executeSQL('KV-198', sql)
        
    def producdelWT(self):
        sql = """
            UPDATE wt.dbo.smbarcode01 SET IM_SANO1 = '{IM_SANO1}',im_sadate = GETDATE(),SMB01 = '{SMB01}',SMB03 = '{SMB03}',IM_SAdate2 = GETDATE()
            where IM_SANO1 is null 
            AND BARCODE = '{BARCODE}'
        """.format(**self.__dict__)
        DBComector.executeSQL('KV-198', sql)

    def barcodeDelData(self):
        self.SMB04 = "'"+ self.beh_no + "'"
        if self.beh_no=="N" or self.beh_no=="I":
            self.SMB04 = "'N','I'"
            
        sql = """
            select * from SMbarcode01
            where
            beh_no in ({SMB04})
            and (IM_SANO1 in ('刪除','提領') or im_sano1 like 'KV0004-24%' )
            and (IM_SAdate = '{IM_SAdate}' or  datediff(day,IM_SAdate2 , '{IM_SAdate}')=0)
            and (SMB03 IS NULL or SMB03 = 'Y')
        """.format(**self.__dict__)
        logging.info(sql)
        return DBComector.executeQuery('KV', sql)

    def barcodeReDel(self):
        sql = """
            UPDATE smbarcode01 SET IM_SANO1=null
            where 
            id = '{id}'
        """.format(**self.__dict__)
        DBComector.executeSQL('KV', sql)
        
    def WTbarcodeReDel(self):
        sql = """
            
            UPDATE WTQuery.dbo.WeighRecord{SMB02} SET Status = 'O',InWHno='' where barcode = '{BARCODE}'
            UPDATE WT.dbo.WeighRecord SET Status = 'O',InWHno='' where barcode = '{BARCODE}'
        """.format(**self.__dict__)
        DBComector.executeSQL('KV-198', sql)

    def barcodnPick(self):
        sql = """
            select SM.SM_DATE,SM.PR_NO,SM.PR_NAME,SM.BARCODE,SM.PR_WEIGHT,SM.PR_OKW,SM.id from SMbarcode01 SM
            LEFT JOIN ITFILE_D ITF on ITF.BARCODE = SM.BARCODE and ITF.STATUS = 'N' and ITF.IS_DEL = '0' and CR_USERNO in (select USERNO from ZUSER where FACTORY_NO = '{beh_no}')
            where
            SM.beh_no = '{beh_no}'
            and SM.IM_SANO1 is null
            and ITF.BARCODE is null

            ORDER BY SM_DATE,PR_NO
        """.format(**self.__dict__)
        return DBComector.executeQuery('KV', sql)

    def get_warehouse(self):
        sql = """
            select BARCODE from SMBARcode01
            where
            BARCODE = '{BARCODE}'
            and beh_no = '{beh_no}'
            and IM_SANO1 is null
        """.format(**self.__dict__)
        return DBComector.executeQuery('KV', sql)

    def up_warehouse(self):
        sql = """
            UPDATE smbarcode01 SET IM_SANO1 = '{IM_SANO1}',im_sadate = GETDATE(),SMB01 = '{SMB01}',IM_SAdate2 = GETDATE()
            where 
            BARCODE = '{BARCODE}'
            and beh_no = '{beh_no}'
            and IM_SANO1 is null
        """.format(**self.__dict__)
        DBComector.executeSQL('KV', sql)

    def in_warehouse(self):
        sql = """
        INSERT into SMbarcode01
            (SM_DATE,PR_NO,PR_NAME,PR_SIZE,PR_UP,PR_DOWN,PR_BST,PR_CENT,PR_WEIGHT,PR_WATER,PR_OKW,SAVETIME,
            BARCODE,MADETIME,USERIDS,PR_DATE,Bmany,CAR_NO,VFPdate,beh_no,IM_SANO1,im_sadate,SMB01,GETDATE,barctype,SMB02,IM_SAdate2,DEREMARK)
            select 
            SM_DATE,PR_NO,PR_NAME,PR_SIZE,PR_UP,PR_DOWN,PR_BST,PR_CENT,PR_WEIGHT,PR_WATER,PR_OKW,SAVETIME,
            BARCODE,MADETIME,USERIDS,PR_DATE,Bmany,CAR_NO,VFPdate,beh_no='{beh_no}',IM_SANO1 = '{IM_SANO1}',im_sadate = GETDATE(),SMB01 = '{SMB01}',GETDATE,barctype,SMB02='B',IM_SAdate2 = GETDATE(),DEREMARK
            from SMBARcode01
            where
            Barcode = '{BARCODE}'
            and SMB02 = 'A'
            and (IM_SANO1 <> '刪除' or IM_SANO1 is null)
        """.format(**self.__dict__)
        DBComector.executeSQL('KV', sql)

    def up_warehouse_A(self):
        sql = """
            UPDATE smbarcode01 SET IM_SANO1 = '{SMB01}',im_sadate = GETDATE(),SMB01 = '{SMB01}',IM_SAdate2 = GETDATE()
            where 
            BARCODE = '{BARCODE}'
            and SMB02 = 'A'
            and IM_SANO1 is null
            and beh_no not in ('D','H')
        """.format(**self.__dict__)
        DBComector.executeSQL('KV', sql)
