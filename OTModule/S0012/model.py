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

def getOGB(en,date,date1):
        sql = f""" select * from (
        SELECT OGB31,OGB32,TO_CHAR(IMMUD13,'YYYY/MM/DD')AS IMMUD13,OGA032,IMNUD06,IMN03,IMNUD10,IMN32,IMN06,SUBSTR(ima02, 1, 20) as IMA02,IMNUD05,IMN01,IMN02,IMN04,IMM04,' ' LOTNO FROM imn_file
        LEFT JOIN imm_file ON imm01=imn01 
        LEFT JOIN IMA_FILE ON ima01 = imn03
				left join ogb_file on imnud06=ogb01 and imnud11=ogb03
				left join oga_file on oga01=ogb01 
        WHERE 
        ta_imm001 = '{en}'
        
		AND to_char(immud13,'YYYY-MM-DD') in ( '{date}','{date1}')
        --AND ta_imm009 in ('T','Y')
        AND SUBSTR(imm01,2,4) in ('M041','M045')
        AND not imnud06 is null
        AND substr(imn03,1,1) <> 'M'
        AND not Imnud05 is null
		
        union all
        select OGB31,OGB32,to_char(oga69,'YYYY/MM/DD')AS IMMUD13,oga032,ogb01 , ogb04 ,case when ogb17='N' then ogbud08 else ta_ogg01 end as imnud10
        ,case when ogb17='N' then OGB912 else OGG12 end as IMN32
		 ,case when ogb17='N' then ogb092 else ogg092 end as imn06,SUBSTR(ima02, 1, 20) as ima02 ,case when ogb17='N' then ogbud02 else ta_ogg05 end as imnud05
         ,' ' as imn01 ,0 as imn02,case when ogb17='N' then ogb09 else ogg09 end as IMN04
         ,OGACONF as imm04,' ' LOTNO 
		 from ogb_file a
		 left join oga_file  b on oga01=ogb01 
		 	 LEFT JOIN IMA_FILE ON ima01 = ogb04
			 LEFT JOIN ogg_file ON ogg01=ogb01 AND ogg03=ogb03 AND ogg20='1' AND ta_ogg01>0
		 where  
		   to_char(oga69,'YYYY-MM-DD') in ( '{date}','{date1}')
			 and (ima02 like '去皮%' or ima02 like '帶皮胸丁%' or ima02 like '里肌%')
			 AND substr(ogb04,1,1) <> 'M'
			 AND ogaud02 in ('T','Y')		
			and  oga41 = 'C10119'
            ) T
        order by ima02,OGA032
        """
        #AND (ima02 like '去皮%' or ima02 like '帶皮胸丁%' or ima02 like '里肌%')
        #logging.info(sql)
        return DBComector.executeQuery('tiptop-kv', sql)
        

def up_IMNLotno(sql,sqllist):

    DBComector.executeList('KV',sql, sqllist)
    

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
    
