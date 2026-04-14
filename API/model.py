import io
from model import base
from DBConnect import DBComector
import logging, datetime

log_filename = 'APIScan-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\Test\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')
def ZUSER_Login(user,password):
    sql = f"""
        select USERNO,FA_sname from ZUSER
        LEFT JOIN SMfactor on FACTORY_NO = barcode_en
        where
        USERNO = '{user}'
        and PASWRD = '{password}'
    """
    return DBComector.executeQuery('KV', sql)

def pickList(en):
    add = {'en': en}
    sql = """
    SELECT ogb01,ogb04,sum(ogbud08) as ogbud08,ogbud02,SUBSTR(ogb092, 1, 6) || nvl(lot02,SUBSTR(ogb092, 7)) as ogb092,ta_ima011,ta_ima012,ogb01_1 FROM (
        --出貨單+不含多倉儲
        SELECT ogb01,ogb04,ogbud08,ogbud02,ogb092,ima02 as ta_ima011,ta_ima012,ogb01 ogb01_1 FROM ogb_file
        LEFT JOIN oga_file ON oga01=ogb01 
        LEFT JOIN IMA_FILE ON ima01 = ogb04
        WHERE 
        oga41='{en}'
        AND ogaud02 in ('T','Y')
        AND substr(ogb04,1,1) <> 'M'
        AND ogb17='N' and to_char(oga02,'YYYY/MM/DD') >= to_char(SYSDATE-2, 'YYYY/MM/DD') 
        Union All
        --出貨單+含多倉儲
        SELECT ogb01,ogb04,ta_ogg01,ta_ogg05,ogg092,ima02 as ta_ima011,ta_ima012,ogb01 ogb01_1 FROM ogb_file
        LEFT JOIN ogg_file ON ogg01=ogb01 AND ogg03=ogb03 AND ogg20='1' AND ta_ogg01>0
        LEFT JOIN oga_file ON oga01=ogb01
        LEFT JOIN IMA_FILE ON ima01 = ogb04 
        WHERE 
        oga41 = '{en}'
        AND ogaud02 in ('T','Y')
        AND substr(ogb04,1,1) <> 'M'
        AND ogb17='Y'
        AND ta_ogg01>0 and to_char(oga02,'YYYY/MM/DD') >= to_char(SYSDATE-2, 'YYYY/MM/DD') 
        Union All
        --調撥單
        SELECT imn01,imn03,imnud10,imnud05,imn06,ima02 as ta_ima011,ta_ima012,imn01 ogb01_1 FROM imn_file
        LEFT JOIN imm_file ON imm01=imn01 
        LEFT JOIN IMA_FILE ON ima01 = imn03
        WHERE 
        ta_imm001 = '{en}'
        AND ta_imm009 in ('T','Y')
        and to_char(imm02,'YYYY/MM/DD') >= to_char(SYSDATE-1, 'YYYY/MM/DD') 
        AND SUBSTR(imm01,2,4) in ('M040','M041','M045')
        AND substr(imn03,1,1) <> 'M'
        AND not Imnud05 is null
        Union All
        --含有零散併單
        SELECT ta_imm020 as imn01,imn03,imnud10,imnud05,imn06,ima02 as ta_ima011,ta_ima012,ta_imm020 ogb01_1 FROM imn_file
        LEFT JOIN imm_file ON imm01=imn01 
        LEFT JOIN IMA_FILE ON ima01 = imn03
        WHERE 
        ta_imm001 = '{en}'
        AND ta_imm009 in ('T','Y')
        AND SUBSTR(imm01,2,4) in ('M040')
        and to_char(imm02,'YYYY/MM/DD') >= to_char(SYSDATE-2, 'YYYY/MM/DD') 
        AND substr(imn03,1,1) <> 'M'
        AND not Imnud05 is null
        AND ta_imm020 like '%M%'
        Union All
        --有客戶訂單調撥
        SELECT imnud06,imn03,imnud10,imnud05,imn06,ima02 as ta_ima011,ta_ima012,imn01 ogb01_1 FROM imn_file
        LEFT JOIN imm_file ON imm01=imn01 
        LEFT JOIN IMA_FILE ON ima01 = imn03
        WHERE 
        ta_imm001 = '{en}'
        and to_char(imm02,'YYYY/MM/DD') >= to_char(SYSDATE-2, 'YYYY/MM/DD') 
        AND ta_imm009 in ('T','Y')
        AND SUBSTR(imm01,2,4) in ('M041','M045')
        AND not imnud06 is null
        AND substr(imn03,1,1) <> 'M'
        AND not Imnud05 is null
    ) TT1 
    left join LOT_FILE on SUBSTR(ogb092, 7) =lot01
    group by ogb01,ogb04,ogbud02,ogb092,ta_ima011,ta_ima012,ogb01_1,lot02  order by ogb01
    """.format(**add)
    return DBComector.executeQuery2('tiptop-kv', sql)

def pickListold(en):
    add = {'en': en}
    sql = """
    SELECT ogb01,ogb04,sum(ogbud08) as ogbud08,ogbud02,ogb092,ta_ima011,ta_ima012,ogb01_1 FROM (
        --出貨單+不含多倉儲
        SELECT ogb01,ogb04,ogbud08,ogbud02,ogb092,ima02 as ta_ima011,ta_ima012,ogb01 ogb01_1 FROM ogb_file
        LEFT JOIN oga_file ON oga01=ogb01 
        LEFT JOIN IMA_FILE ON ima01 = ogb04
        WHERE 
        oga41='{en}'
        AND ogaud02 in ('T','Y')
        AND substr(ogb04,1,1) <> 'M'
        AND ogb17='N' and to_char(oga02,'YYYY/MM/DD') >= to_char(SYSDATE-2, 'YYYY/MM/DD') 
        Union All
        --出貨單+含多倉儲
        SELECT ogb01,ogb04,ta_ogg01,ta_ogg05,ogg092,ima02 as ta_ima011,ta_ima012,ogb01 ogb01_1 FROM ogb_file
        LEFT JOIN ogg_file ON ogg01=ogb01 AND ogg03=ogb03 AND ogg20='1' AND ta_ogg01>0
        LEFT JOIN oga_file ON oga01=ogb01
        LEFT JOIN IMA_FILE ON ima01 = ogb04 
        WHERE 
        oga41 = '{en}'
        AND ogaud02 in ('T','Y')
        AND substr(ogb04,1,1) <> 'M'
        AND ogb17='Y'
        AND ta_ogg01>0 and to_char(oga02,'YYYY/MM/DD') >= to_char(SYSDATE-2, 'YYYY/MM/DD') 
        Union All
        --調撥單
        SELECT imn01,imn03,imnud10,imnud05,imn06,ima02 as ta_ima011,ta_ima012,imn01 ogb01_1 FROM imn_file
        LEFT JOIN imm_file ON imm01=imn01 
        LEFT JOIN IMA_FILE ON ima01 = imn03
        WHERE 
        ta_imm001 = '{en}'
        AND ta_imm009 in ('T','Y')
        and to_char(imm02,'YYYY/MM/DD') >= to_char(SYSDATE-1, 'YYYY/MM/DD') 
        AND SUBSTR(imm01,2,4) in ('M040','M041','M045')
        AND substr(imn03,1,1) <> 'M'
        AND not Imnud05 is null
        Union All
        --含有零散併單
        SELECT ta_imm020 as imn01,imn03,imnud10,imnud05,imn06,ima02 as ta_ima011,ta_ima012,ta_imm020 ogb01_1 FROM imn_file
        LEFT JOIN imm_file ON imm01=imn01 
        LEFT JOIN IMA_FILE ON ima01 = imn03
        WHERE 
        ta_imm001 = '{en}'
        AND ta_imm009 in ('T','Y')
        AND SUBSTR(imm01,2,4) in ('M040')
        and to_char(imm02,'YYYY/MM/DD') >= to_char(SYSDATE-2, 'YYYY/MM/DD') 
        AND substr(imn03,1,1) <> 'M'
        AND not Imnud05 is null
        AND ta_imm020 like '%M%'
        Union All
        --有客戶訂單調撥
        SELECT imnud06,imn03,imnud10,imnud05,imn06,ima02 as ta_ima011,ta_ima012,imn01 ogb01_1 FROM imn_file
        LEFT JOIN imm_file ON imm01=imn01 
        LEFT JOIN IMA_FILE ON ima01 = imn03
        WHERE 
        ta_imm001 = '{en}'
        and to_char(imm02,'YYYY/MM/DD') >= to_char(SYSDATE-2, 'YYYY/MM/DD') 
        AND ta_imm009 in ('T','Y')
        AND SUBSTR(imm01,2,4) in ('M041','M045')
        AND not imnud06 is null
        AND substr(imn03,1,1) <> 'M'
        AND not Imnud05 is null
    ) TT1 
    group by ogb01,ogb04,ogbud02,ogb092,ta_ima011,ta_ima012,ogb01_1 order by ogb01
    """.format(**add)
    return DBComector.executeQuery2('tiptop-kv', sql)    

def pickListcas(en):
    add = {'en': en}
    sql = """
    SELECT ogb01,ogb04,sum(ogbud08) as ogbud08,ogbud02,ogb092,ta_ima011,ta_ima012,ogb01_1 FROM (
        --出貨單+不含多倉儲
        SELECT ogb01,ogb04,ogbud08,ogbud02,ogb092,ima02 as ta_ima011,ta_ima012,ogb01 ogb01_1 FROM ogb_file
        LEFT JOIN oga_file ON oga01=ogb01 
        LEFT JOIN IMA_FILE ON ima01 = ogb04
        WHERE 
        oga41='{en}'
        AND ogaud02 in ('T','Y')
        AND substr(ogb04,1,1) <> 'M'
        AND ogb17='N' and to_char(oga02,'YYYY/MM/DD') > to_char(SYSDATE-2, 'YYYY/MM/DD') 
        Union All
        --出貨單+含多倉儲
        SELECT ogb01,ogb04,ta_ogg01,ta_ogg05,ogg092,ima02 as ta_ima011,ta_ima012,ogb01 ogb01_1 FROM ogb_file
        LEFT JOIN ogg_file ON ogg01=ogb01 AND ogg03=ogb03 AND ogg20='1' AND ta_ogg01>0
        LEFT JOIN oga_file ON oga01=ogb01
        LEFT JOIN IMA_FILE ON ima01 = ogb04 
        WHERE 
        oga41 = '{en}'
        AND ogaud02 in ('T','Y')
        AND substr(ogb04,1,1) <> 'M'
        AND ogb17='Y'
        AND ta_ogg01>0 and to_char(oga02,'YYYY/MM/DD') > to_char(SYSDATE-2, 'YYYY/MM/DD') 
        Union All
        --調撥單
        SELECT imn01,imn03,imnud10,imnud05,imn06,ima02 as ta_ima011,ta_ima012,imn01 ogb01_1 FROM imn_file
        LEFT JOIN imm_file ON imm01=imn01 
        LEFT JOIN IMA_FILE ON ima01 = imn03
        WHERE 
        (ta_imm001 = '{en}' or  ta_imm001 is null) -----20231229
        AND ta_imm009 in ('T','Y','N') -----20231229
        and to_char(imm02,'YYYY/MM/DD') > to_char(SYSDATE-2, 'YYYY/MM/DD') 
        AND SUBSTR(imm01,2,4) in ('M040','M041','M045')
        AND substr(imn03,1,1) <> 'M'
        AND not Imnud05 is null
        Union All
        --含有零散併單
        SELECT ta_imm020 as imn01,imn03,imnud10,imnud05,imn06,ima02 as ta_ima011,ta_ima012,ta_imm020 ogb01_1 FROM imn_file
        LEFT JOIN imm_file ON imm01=imn01 
        LEFT JOIN IMA_FILE ON ima01 = imn03
        WHERE 
        ta_imm001 = '{en}'
        AND ta_imm009 in ('T','Y')
        AND SUBSTR(imm01,2,4) in ('M040')
        and to_char(imm02,'YYYY/MM/DD') > to_char(SYSDATE-2, 'YYYY/MM/DD') 
        AND substr(imn03,1,1) <> 'M'
        AND not Imnud05 is null
        AND ta_imm020 like '%M%'
        Union All
        --有客戶訂單調撥
        SELECT imnud06,imn03,imnud10,imnud05,imn06,ima02 as ta_ima011,ta_ima012,imn01 ogb01_1 FROM imn_file
        LEFT JOIN imm_file ON imm01=imn01 
        LEFT JOIN IMA_FILE ON ima01 = imn03
        WHERE 
        ta_imm001 = '{en}'
        and to_char(imm02,'YYYY/MM/DD') > to_char(SYSDATE-1, 'YYYY/MM/DD') 
        AND ta_imm009 in ('T','Y')
        AND SUBSTR(imm01,2,4) in ('M041','M045')
        AND not imnud06 is null
        AND substr(imn03,1,1) <> 'M'
        AND not Imnud05 is null
    ) TT1 
    
    group by ogb01,ogb04,ogbud02,ogb092,ta_ima011,ta_ima012,ogb01_1 order by ogb01
    """.format(**add)
    filename = r"D:\Logs\2024\202402.txt" 
    with open(filename, "w", encoding="utf-8") as file:
        file.write(sql)    
        
    return DBComector.executeQuery2('tiptop-kv', sql)
    
def getacno(comp,acno):
    sql = f"""
    select acno,acname,actpno from aacno where compid='{comp}' and acno like '{acno}%' order by acno
    """
    logging.info(sql)    
    return DBComector.executeQuery('KV', sql)
#s
def getpjname(comp,acno):
    sql = f"""
    select acno=projectno,acname=projectname from aacProject where compid='{comp}' and projectno  like '{acno}%'
    """
    logging.info(sql)
    return DBComector.executeQuery('KV', sql)

def QSC_User():
    sql = """
    select * from SC_USER
    where
    status = 'Y'
    """
    return DBComector.executeQuery('KV', sql)

def USC_User():
    sql = """
    select * from SC_USER
    WHERE
    CONVERT(varchar(100), SC_USER.[upDate], 111) = CONVERT(varchar(100), GETDATE(), 111)
    """
    return DBComector.executeQuery('KV', sql)

def pbarcode():

    sql = f"""
    select barcode,pname from prodbarcode with(nolock)
    order by barcode
    """
    return DBComector.executeQuery('KV', sql)

def QFactor():
    sql = """
    select FA_no,FA_sname,en,barcode_en,status from SMfactor
    where
    status = 'Y'
    """
    return DBComector.executeQuery('KV', sql)

def UFactor():
    sql = """
    select FA_no,FA_sname,en,barcode_en,status from SMfactor
    where
    CONVERT(varchar(100), SM_upDate, 111) = CONVERT(varchar(100), GETDATE(), 111)
    """
    return DBComector.executeQuery('KV', sql)
    
def APILogInfo(user,log,log1):
    
    sql = f"""
        INSERT INTO APILogInfo
        (ApiName,ApiInfo,ApiInfo1) 
        VALUES
        ('{user}', '{log}','{log1}')
    """
    DBComector.executeSQL('KV', sql)  

def insupdSQL(sql):
    DBComector.executeSQL('BOOL', sql)      