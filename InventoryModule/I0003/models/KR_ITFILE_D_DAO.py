from model import base
from model import KR_ITFILE_D
from DBConnect import DBComector

class ITFILE_D_DAO(KR_ITFILE_D.ITFILE_D):
    def __init__(self):
        super().__init__()

    def get_amount2(self):
        sql = """
        select Q.DOC_TYPE,Q.DOCNO,sum(amount) amount from (
        select ITF.DOC_TYPE,ITF.DOCNO,count(SM.BARCODE) amount from ITFILE_D ITF
        LEFT JOIN ITFILE_M ITF_M on ITF.ISEQ = ITF_M.ISEQ
        LEFT JOIN SMbarcode01 SM on ITF.BARCODE = SM.BARCODE and SM.SMB02 = 'A' AND (SM.IM_SANO1 <> '刪除' or SM.IM_SANO1 is null) and (case when FACTORY_NO = 'D' then SM.IM_SANO1 end is null or case when FACTORY_NO <> 'D' then 1 end = 1 )
        where
        ITF.STATUS = 'N'
        and ITF.IS_DEL = '0'
        and sm.SMB02 ='A'
        --and FACTORY_NO = '{beh_no}'
        GROUP BY ITF.DOC_TYPE,ITF.DOCNO,SM.PR_NO,SM.PR_NAME,SM.PR_SIZE
        HAVING
        count(SM.BARCODE) > 0
        )Q
        GROUP BY Q.DOC_TYPE,Q.DOCNO
        """.format(**self.__dict__)
        return DBComector.executeQuery2('KV', sql)
        
    def get_ship_new(self):
        sql = """
        select Q.DOC_TYPE,Q.DOCNO,sum(amount) amount from (
        select ITF.DOC_TYPE,ITF.DOCNO,count(SM.BARCODE) amount from ITFILE_D ITF
        LEFT JOIN ITFILE_M ITF_M on ITF.ISEQ = ITF_M.ISEQ
        LEFT JOIN SMbarcode01 SM on ITF.BARCODE = SM.BARCODE and SM.SMB02 = 'A' AND (isnull(SM.IM_SANO1,'') <> '刪除') 
        where

        ITF.IS_DEL = 0
        and FACTORY_NO = '{beh_no}'
        and (itf02 in ({Oga01s}) or itf04 in({Oga01s}))
        GROUP BY ITF.DOC_TYPE,ITF.DOCNO,SM.PR_NO,SM.PR_NAME,SM.PR_SIZE
        HAVING
        count(SM.BARCODE) > 0
        )Q
        GROUP BY Q.DOC_TYPE,Q.DOCNO
        """.format(**self.__dict__)
        return DBComector.executeQuery2('KV', sql)
    
    def get_ship(self):
        sql = """
        select Q.DOC_TYPE,Q.DOCNO,sum(amount) amount from (
        select ITF.DOC_TYPE,ITF.DOCNO,count(SM.BARCODE) amount from ITFILE_D ITF
        LEFT JOIN ITFILE_M ITF_M on ITF.ISEQ = ITF_M.ISEQ
        LEFT JOIN SMbarcode01 SM on ITF.BARCODE = SM.BARCODE and SM.SMB02 = 'A' AND (isnull(SM.IM_SANO1,'') <> '刪除') 
        where

        ITF.IS_DEL = 0
        and FACTORY_NO = '{beh_no}'
        GROUP BY ITF.DOC_TYPE,ITF.DOCNO,SM.PR_NO,SM.PR_NAME,SM.PR_SIZE
        HAVING
        count(SM.BARCODE) > 0
        )Q
        GROUP BY Q.DOC_TYPE,Q.DOCNO
        """.format(**self.__dict__)
        return DBComector.executeQuery2('KV', sql)

    def up_PickCargo(self):
        sql = """
            update ITFILE_D set IM_SANO1 = '{IM_SANO1}',STATUS='{STATUS}',beh_no='{beh_no}',ITF01='{ITF01}',UP_DATE='{UP_DATE}' 
            from ITFILE_D ITF
            LEFT JOIN ITFILE_M ITF_M on ITF.ISEQ = ITF_M.ISEQ
            LEFT JOIN SMbarcode01 SM on ITF.BARCODE = SM.BARCODE and SM.SMB02 = 'A' AND (SM.IM_SANO1 <> '刪除' or SM.IM_SANO1 is null)
            where
            ITF.DOC_TYPE = '{DOC_TYPE}'
            and ITF.DOCNO = '{DOCNO}'
            and ITF.IS_DEL = '0'
            and ITF.STATUS = 'N'
            and FACTORY_NO = '{beh_no}'
        """.format(**self.__dict__)
        DBComector.executeSQL('KV', sql)

    def get_PickCargo2(self):
        sql = """
            select ITF.DOC_TYPE,ITF.DOCNO,SM.PR_NO,SM.PR_NAME,substring(SM.BARCODE,9,1) en,CONVERT(varchar(100), SM.SM_DATE, 12) date,
            SM.PR_SIZE,sum(SM.PR_OKW) PR_OKW,count(SM.BARCODE) amount,sm.USERIDS,FLG='' from ITFILE_D ITF
            LEFT JOIN ITFILE_M ITF_M on ITF.ISEQ = ITF_M.ISEQ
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
        
    def get_itfd(self):
        sql = """
            select ITF.DOC_TYPE,ITF.DOCNO,SM.PR_NO,SM.PR_NAME,substring(SM.BARCODE,9,1) en,CONVERT(varchar(100), SM.SM_DATE, 12) date,
            SM.PR_SIZE,sum(SM.PR_OKW) PR_OKW,count(SM.BARCODE) amount,sm.USERIDS,FLG=''
            ,lotno=case when USERIDS ='TF' then 'TF' else right(deremark,4) end from ITFILE_D ITF
            LEFT JOIN ITFILE_M ITF_M on ITF.ISEQ = ITF_M.ISEQ
            LEFT JOIN SMbarcode01 SM on ITF.BARCODE = SM.BARCODE and SM.SMB02 = 'A' AND (isnull(SM.IM_SANO1,'')<> '刪除' ) 
            where
            ITF.IS_DEL = 0
            and sm.beh_no <>'F'
            and FACTORY_NO = '{beh_no}'
            and sm.SMB02 ='A'
            and (docno='{DOCNO}' or right(itf04,4)='{DOCNO}')
            and ITF.cr_date >= getdate()-10
            --and (itf02 in ({Oga01s}) or itf04 in({Oga01s}))
            GROUP BY ITF.DOC_TYPE,ITF.DOCNO,SM.PR_NO,SM.PR_NAME,SM.PR_SIZE,substring(SM.BARCODE,9,1),SM.SM_DATE,sm.USERIDS,DEREMARK
            HAVING
            count(SM.BARCODE) > 0
        """.format(**self.__dict__)
        return DBComector.executeQuery2('KV', sql)  