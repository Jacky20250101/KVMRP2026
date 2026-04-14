from model import base
from DBConnect import DBComector

class IMN_FILE():
    def __init__(self):
        self.IMN01 = str()
        self.IMMUD13 = str()
        self.TA_IMM001 = str()
    def get(self):
        sql = """
        select distinct imnud06 from KV.imn_file 
        where imn01='{IMN01}' 
        and not imnud06 is null
        """.format(**self.__dict__)
        return DBComector.executeQuery('tiptop-kv', sql)

    def get2(self):
        sql = """
            select distinct IMN01,IMNUD06,IMM03,IMM04 from KV.imn_file
            LEFT JOIN KV.IMM_FILE ON IMM01 = IMN01  
            where 
            IMMUD13=TO_date('{IMMUD13}','yyyy-mm-dd')
            and TA_IMM001 = '{TA_IMM001}'
            and immconf <>'X'
            and not imnud06 is null
            and SUBSTR(imm01,2,4) in ('M040','M041','M045')
            and ta_imm009 ='Y'
        """.format(**self.__dict__)
        return DBComector.executeQuery2('tiptop-kv', sql)
        
    def get23(self):
        sql = """
            select distinct IMN01,IMNUD06,IMM03,IMM04 from KV.imn_file
            LEFT JOIN KV.IMM_FILE ON IMM01 = IMN01  
            where 
            IMMUD13=TO_date('{IMMUD13}','yyyy-mm-dd')
            and TA_IMM001 = '{TA_IMM001}'
            and immconf <>'X'
            and SUBSTR(imm01,2,4) in ('M040','M041','M045')
            and ta_imm009 ='Y'
        """.format(**self.__dict__)
        return DBComector.executeQuery2('tiptop-kv', sql)
        
    def getYC(self):
        sql = """
            select distinct IMN01,IMNUD06,IMM03,IMM04 from KV.imn_file
            LEFT JOIN KV.IMM_FILE ON IMM01 = IMN01  
            where 
            IMMUD13=TO_date('{IMMUD13}','yyyy-mm-dd')
            and TA_IMM001 = '{TA_IMM001}'
            and immconf <>'X'
            and not imnud06 is null
            and SUBSTR(imm01,2,4) in ('M040','M041','M045')
            and ta_imm009 in ('Y','C')
        """.format(**self.__dict__)
        return DBComector.executeQuery2('tiptop-kv', sql)
        
    def get3(self):
        sql = """
            select  IMN01,IMNUD06,IMNUD10 from KV.imn_file
            LEFT JOIN KV.IMM_FILE ON IMM01 = IMN01  
            where 
            IMMUD13=TO_date('{IMMUD13}','yyyy-mm-dd')
            and TA_IMM001 = '{TA_IMM001}'
            and immconf <>'X'
            and SUBSTR(imm01,2,4) in ('M040','M041','M045')
            and ta_imm009 ='Y'
            union all
            select OGB01,OGB01 as IMNUD06 ,ta_ogg01 from kv.oga_file a
			inner join kv.ogb_file b on b.ogb01=a.oga01 
			inner join kv.ogg_file c on b.ogb01=c.ogg01 and b.ogb03=c.ogg03
			where oga69 =TO_date('{IMMUD13}','yyyy-mm-dd') 
			and ogb17='Y'
            and oga41='{TA_IMM001}' 
            union all
            select ogb01,ogb01 as imnud06,ogbud08 from kv.ogb_file b
            inner join  kv.oga_file a on b.ogb01=a.oga01 
            where b.ogb17='N'       
            and oga69 =TO_date('{IMMUD13}','yyyy-mm-dd') 
			and ogbud08 >0
            and oga41='{TA_IMM001}' 
        """.format(**self.__dict__)
        return DBComector.executeQuery2('tiptop-kv', sql)
    