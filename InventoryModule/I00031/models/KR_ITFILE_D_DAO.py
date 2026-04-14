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
        and FACTORY_NO = '{beh_no}'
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
        and datediff(day,cr_date,'{NDATE}')=0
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
            SM.PR_SIZE,sum(SM.PR_OKW) PR_OKW,count(SM.BARCODE) amount,sm.USERIDS,FLG=''
            ,lotno=case when USERIDS ='TF' then 'TF'
			when DEREMARK is null then case when USERIDS in('C06','CD6') then 'BC' when USERIDS in('N06','ND6')  then 'B' when USERIDS in('Y06') then 'Y' when USERIDS in('G0') then 'C'  end
			 when len(DEREMARK)=10 then right(DEREMARK,4) 
			 when len(DEREMARK)=7  then right(DEREMARK,1)
             when len(DEREMARK)>=6 or len(DEREMARK)<=9 then 
			 case when USERIDS in('C06','CD6','N06','ND6') and right(DEREMARK,2)='CN'  then 'BC' 
			 when USERIDS in('C06','CD6','N06','ND6') and right(DEREMARK,2)='NN'  then 'B' 
             when USERIDS in('C06','CD6','N06','ND6') and right(DEREMARK,2) in ('NT','BT')  then 'BT'
             when USERIDS in('N06','ND6','C06','CD6') and right(DEREMARK,2)='BC' then 'BC'
			 when USERIDS in('N06','ND6','C06','CD6') and right(DEREMARK,2)='CT' then 'BCT'
             when USERIDS in('N06','ND6') and len(DEREMARK)=6 then 'B'
			 when USERIDS in('C06','CD6') and len(DEREMARK)=6 then 'BC'
			 when USERIDS ='Y06' then 'Y' when USERIDS ='F06' then 'FS'+ right(DEREMARK,2) when USERIDS in('G0') then 'C' end
             else ''
			 end
            
            from ITFILE_D ITF
            LEFT JOIN ITFILE_M ITF_M on ITF.ISEQ = ITF_M.ISEQ
            LEFT JOIN SMbarcode01 SM on ITF.BARCODE = SM.BARCODE and SM.SMB02 = 'A' AND (SM.IM_SANO1 <> '刪除' or SM.IM_SANO1 is null) and (case when FACTORY_NO = 'D' then SM.IM_SANO1 end is null or case when FACTORY_NO <> 'D' then 1 end = 1 )
            where
            ITF.IS_DEL = '0'
            and ITF.STATUS = 'N'
            and sm.beh_no not in ('F')
            and FACTORY_NO = '{beh_no}'
            and ITF.CR_DATE >= getdate()-10
            GROUP BY ITF.DOC_TYPE,ITF.DOCNO,SM.PR_NO,SM.PR_NAME,SM.PR_SIZE,substring(SM.BARCODE,9,1),SM.SM_DATE,sm.USERIDS,deremark,CAR_NO
            HAVING
            count(SM.BARCODE) > 0
        """.format(**self.__dict__)
        return DBComector.executeQuery2('KV', sql)
        
    def get_PickCargo2_1214(self):
        sql = """
            select ITF.DOC_TYPE,ITF.DOCNO,SM.PR_NO,SM.PR_NAME,substring(SM.BARCODE,9,1) en,CONVERT(varchar(100), SM.SM_DATE, 12) date,
            SM.PR_SIZE,sum(SM.PR_OKW) PR_OKW,count(SM.BARCODE) amount,sm.USERIDS,FLG=''
            ,lotno=case when USERIDS='Y06' then 'Y' when USERIDS='F06' then 'FS'+right(deremark,2) when userids='G0' then 'C' when deremark = null then '' when right(deremark,2)='CN' then 'BC' when right(deremark,2)='CT' then 'BCT' when right(deremark,2)='NN' then 'B' else '' end 
            from ITFILE_D ITF
            LEFT JOIN ITFILE_M ITF_M on ITF.ISEQ = ITF_M.ISEQ
            LEFT JOIN SMbarcode01 SM on ITF.BARCODE = SM.BARCODE and SM.SMB02 = 'A' AND (SM.IM_SANO1 <> '刪除' or SM.IM_SANO1 is null) and (case when FACTORY_NO = 'D' then SM.IM_SANO1 end is null or case when FACTORY_NO <> 'D' then 1 end = 1 )
            where
            ITF.IS_DEL = '0'
            and ITF.STATUS = 'N'
            and sm.beh_no not in ('F')
            and FACTORY_NO = '{beh_no}'
            and (ITF.DOCNO = '{DOCNO}' or ITF04='{OGA01}')
            GROUP BY ITF.DOC_TYPE,ITF.DOCNO,SM.PR_NO,SM.PR_NAME,SM.PR_SIZE,substring(SM.BARCODE,9,1),SM.SM_DATE,sm.USERIDS,deremark
            HAVING
            count(SM.BARCODE) > 0
        """.format(**self.__dict__)
        return DBComector.executeQuery2('KV', sql)
        
    def get_PickCargoNI(self):
        sql = """
            select ITF.DOC_TYPE,ITF.DOCNO,SM.PR_NO,SM.PR_NAME,substring(SM.BARCODE,9,1) en,CONVERT(varchar(100), SM.SM_DATE, 12) date,
            SM.PR_SIZE,sum(SM.PR_OKW) PR_OKW,count(SM.BARCODE) amount,sm.USERIDS,FLG=''
            ,lotno=case when USERIDS='Y06' then 'Y' when USERIDS='F06' then 'FS'+right(deremark,2) when userids='G0' then 'C' when deremark = null then '' when right(deremark,2)='CN' then 'BC' when right(deremark,2)='CT' then 'BCT' when right(deremark,2)='NN' then 'B' else '' end 
            from ITFILE_D ITF
            LEFT JOIN ITFILE_M ITF_M on ITF.ISEQ = ITF_M.ISEQ
            LEFT JOIN SMbarcode01 SM on ITF.BARCODE = SM.BARCODE and SM.SMB02 = 'A' AND (SM.IM_SANO1 <> '刪除' or SM.IM_SANO1 is null) and (case when FACTORY_NO = 'D' then SM.IM_SANO1 end is null or case when FACTORY_NO <> 'D' then 1 end = 1 )
            where
            ITF.IS_DEL = '0'
            and ITF.STATUS = 'N'
            and FACTORY_NO = '{beh_no}'
            and sm.beh_no not in ('F','D')
            GROUP BY ITF.DOC_TYPE,ITF.DOCNO,SM.PR_NO,SM.PR_NAME,SM.PR_SIZE,substring(SM.BARCODE,9,1),SM.SM_DATE,sm.USERIDS,deremark
            HAVING
            count(SM.BARCODE) > 0
        """.format(**self.__dict__)
        return DBComector.executeQuery2('KV', sql)
        
        
        #case when USERIDS='Y06' then 'KYNN' 
		#	when USERIDS='F06' then 'FS'+right(deremark,2)
		#	when userids='G0' then 'C' when USERIDS='TF' then 'TF'
		#	when len(CAR_NO)=4 then CAR_NO
		#	when DEREMARK is null then case when USERIDS in('C06','CD6') then 'BC' when USERIDS in('N06','ND6') then 'B' end
		#	else case when right(deremark,2)='NN' then 'B' when right(deremark,2)='CN' then 'BC' when right(deremark,2)='NT' then 'BT' else right(deremark,2) end
		#	end