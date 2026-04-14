from model import base
from DBConnect import DBComector

class ITFILE_D():
    def __init__(self):
        self.tableName = "ITFILE_D"
        self.ISEQ = str()
        self.DSEQ = str()
        self.FUNC = str()
        self.DOCNO = str()
        self.BARCODE = str()
        self.NDATE = str()
        self.CR_USERNO = str()
        self.SPEC = str()
        self.DOC_TYPE = str()
        self.beh_no = str()
        self.IM_SANO1 = str()
        self.STATUS =str()
        self.UP_DATE = str()
        self.ITF01 = str()
        self.ITF02 = str()
        self.ITF03 = str()
        self.ITF04 = str()

    def creat(self):
        sql = """
            INSERT INTO ITFILE_D
             (ISEQ,DSEQ,FUNC,DOCNO,BARCODE,NDATE,STATUS,IS_LOCK,IS_DEL,CR_DATE,CR_USERNO,UP_DATE,UP_USERNO,SPEC,DOC_TYPE,ITF01,ITF02,ITF03,ITF04) 
             VALUES 
             ('{ISEQ}', '{DSEQ}', '{FUNC}', '{DOCNO}', '{BARCODE}', '{NDATE}', 'N','0','0', GETDATE(), '{CR_USERNO}', GETDATE(), 'Admin', '{SPEC}', '{DOC_TYPE}','{ITF01}','{ITF02}','{ITF03}','{ITF04}')
        """.format(**self.__dict__)
        DBComector.executeSQL('KV', sql)

    def get_ISEQ(self):
        sql="""
            select DISTINCT ITA.ISEQ from ITFILE_D as ITA
            where
            DOC_TYPE = '{DOC_TYPE}'
            and DOCNO = '{DOCNO}'
            and IM_SANO1 is null
            and STATUS = 'N'
            and IS_DEL = '0'
            and CR_DATE >=getdate()-10
        """.format(**self.__dict__)
        return DBComector.executeQuery('KV', sql)

    def get_DSEQ(self):
        sql = """
            select max(DSEQ) DSEQ from ITFILE_D
            where
            ISEQ = '{ISEQ}'
        """.format(**self.__dict__)
        return DBComector.executeQuery('KV', sql)

    def get_amount(self):
        sql = """
        select sum(amount) amount from (
        select count(SM.BARCODE) amount from ITFILE_D ITF
        left join ZUSER on USERNO = CR_USERNO
        LEFT JOIN SMbarcode01 SM on ITF.BARCODE = SM.BARCODE and SM.SMB02 = 'A' AND (SM.IM_SANO1 <> '刪除' or SM.IM_SANO1 is null)
        where
        ITF.DOC_TYPE = '{DOC_TYPE}'
        and ITF.DOCNO = '{DOCNO}'
        and ITF.STATUS = 'N'
        and ITF.IS_DEL = '0'
        and FACTORY_NO = '{beh_no}'
        GROUP BY ITF.DOC_TYPE,ITF.DOCNO,SM.PR_NO,SM.PR_NAME,SM.PR_SIZE
        HAVING
        count(SM.BARCODE) > 0
        )Q
        """.format(**self.__dict__)
        return DBComector.executeQuery('KV', sql)

    def get_amount2(self):
        sql = """
        select Q.DOC_TYPE,Q.DOCNO,sum(amount) amount from (
        select ITF.DOC_TYPE,ITF.DOCNO,count(SM.BARCODE) amount from ITFILE_D ITF
        left join ZUSER on USERNO = CR_USERNO
        LEFT JOIN SMbarcode01 SM on ITF.BARCODE = SM.BARCODE and SM.SMB02 = 'A' AND (SM.IM_SANO1 <> '刪除' or SM.IM_SANO1 is null) and (case when FACTORY_NO = 'D' then SM.IM_SANO1 end is null or case when FACTORY_NO <> 'D' then 1 end = 1 )
        where
        ITF.STATUS = 'N'
        and ITF.IS_DEL = '0'
        and FACTORY_NO = '{beh_no}'
        GROUP BY ITF.DOC_TYPE,ITF.DOCNO,SM.PR_NO,SM.PR_NAME,SM.PR_SIZE
        HAVING
        count(SM.BARCODE) > 0
        )Q
        GROUP BY Q.DOC_TYPE,Q.DOCNO
        """.format(**self.__dict__)
        return DBComector.executeQuery2('KV', sql)

    def get_PickCargo(self):
        sql = """
        select ITF.DOC_TYPE,ITF.DOCNO,SM.PR_NO,SM.PR_NAME,substring(SM.BARCODE,9,1) en,CONVERT(varchar(100), SM.SM_DATE, 12) date,
        SM.PR_SIZE,sum(SM.PR_OKW) PR_OKW,count(SM.BARCODE) amount from ITFILE_D ITF
        LEFT JOIN ZUSER on ITF.CR_USERNO = USERNO
        LEFT JOIN SMbarcode01 SM on ITF.BARCODE = SM.BARCODE and SM.SMB02 = 'A' AND (SM.IM_SANO1 <> '刪除' or SM.IM_SANO1 is null)
        where
        ITF.DOC_TYPE = '{DOC_TYPE}'
        and ITF.DOCNO = '{DOCNO}'
        and ITF.IS_DEL = '0'
        and ITF.STATUS = 'N'
        and FACTORY_NO = '{beh_no}'
        GROUP BY ITF.DOC_TYPE,ITF.DOCNO,SM.PR_NO,SM.PR_NAME,SM.PR_SIZE,substring(SM.BARCODE,9,1),SM.SM_DATE
        HAVING
        count(SM.BARCODE) > 0
        """.format(**self.__dict__)
        return DBComector.executeQuery('KV', sql)

    def get_PickCargo2(self):
        sql = """
            select ITF.DOC_TYPE,ITF.DOCNO,SM.PR_NO,SM.PR_NAME,substring(SM.BARCODE,9,1) en,CONVERT(varchar(100), SM.SM_DATE, 12) date,
            SM.PR_SIZE,sum(SM.PR_OKW) PR_OKW,count(SM.BARCODE) amount,sm.USERIDS,flg='' from ITFILE_D ITF
            LEFT JOIN ZUSER on ITF.CR_USERNO = USERNO
            LEFT JOIN SMbarcode01 SM on ITF.BARCODE = SM.BARCODE and SM.SMB02 = 'A' AND (SM.IM_SANO1 <> '刪除' or SM.IM_SANO1 is null) and (case when FACTORY_NO = 'D' then SM.IM_SANO1 end is null or case when FACTORY_NO <> 'D' then 1 end = 1 )
            where
            ITF.IS_DEL = '0'
            and ITF.STATUS = 'N'
            and FACTORY_NO = '{beh_no}'
            GROUP BY ITF.DOC_TYPE,ITF.DOCNO,SM.PR_NO,SM.PR_NAME,SM.PR_SIZE,substring(SM.BARCODE,9,1),SM.SM_DATE,sm.USERIDS
            HAVING
            count(SM.BARCODE) > 0
        """.format(**self.__dict__)
        return DBComector.executeQuery2('KV', sql)

    def up_PickCargo(self):
        sql = """
            update ITFILE_D set IM_SANO1 = '{IM_SANO1}',STATUS='{STATUS}',beh_no='{beh_no}',ITF01='{ITF01}',UP_DATE='{UP_DATE}' 
            from ITFILE_D ITF
            LEFT JOIN ZUSER on ITF.CR_USERNO = USERNO
            LEFT JOIN SMbarcode01 SM on ITF.BARCODE = SM.BARCODE and SM.SMB02 = 'A' AND (SM.IM_SANO1 <> '刪除' or SM.IM_SANO1 is null)
            where
            ITF.DOC_TYPE = '{DOC_TYPE}'
            and ITF.DOCNO = '{DOCNO}'
            and ITF.IS_DEL = '0'
            and ITF.STATUS = 'N'
            and FACTORY_NO = '{beh_no}'
        """.format(**self.__dict__)
        DBComector.executeSQL('KV', sql)

    def get_SM_warehouse(self):
        sql="""
        select ITF.BARCODE
        from ITFILE_D ITF
        LEFT JOIN ITFILE_M ITFM on ITFM.ISEQ = ITF.ISEQ
        where
        ITF.IM_SANO1 = '{IM_SANO1}'
        and ITFM.FACTORY_NO = '{beh_no}'
        """.format(**self.__dict__)
        return DBComector.executeQuery('KV', sql)

    def up_del(self):
        sql = f"""
            update ITFILE_D set IS_DEL = 1,STATUS = 'E'
            where
            ITF02 = '{self.ITF02}'
            and IS_DEL = 0
            and STATUS = 'N'
            and BARCODE = '{self.BARCODE}'
        """
        DBComector.executeSQL('KV', sql)