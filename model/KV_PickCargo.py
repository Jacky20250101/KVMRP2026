from model import base
from DBConnect import DBComector

class PickCargo():
    def __init__(self):
        self.oga41 = str()
        self.oga69 = str()

    def get(self):
        sql = """
            SELECT DISTINCT Oga01,to_char(Oga02,'yyyy-mm-dd') OGA02,Oga04,occ02 
            FROM (
            select oga01,Oga02,Oga04,occ02 
            from KV.oga_file 
            left join KV.occ_file on oga04 = occ01
            where oga69 =TO_date('{oga69}','yyyy-mm-dd') 
            and oga41 ='{oga41}' 
            and (ogaconf <>'X' or (ogaconf ='Y' and OGA01 LIKE '__503%')) 
            and ogaud02 ='Y' 
            Union All 
            select imm01,imm02,ta_imm002,occ02 
            from KV.imm_file
            left join KV.occ_file on ta_imm002 = occ01 
            where immud13=TO_date('{oga69}','yyyy-mm-dd') 
            and ta_imm001 = '{oga41}' 
            and immconf <>'X' 
            and SUBSTR(imm01,2,4) in ('M040','M041','M045') 
            and ta_imm009 ='Y' 
            Union All 
            select oga01,Oga02,Oga04,occ02 from IMN_FILE
            LEFT JOIN IMM_FILE ON IMN01 = IMM01
            LEFT JOIN OGA_FILE ON IMNUD06 = OGA01
            left join KV.occ_file on oga04 = occ01
            WHERE
            IMNUD06 IS NOT NULL
            and immud13=TO_date('{oga69}','yyyy-mm-dd') 
            and ta_imm001 = '{oga41}' 
            and immconf <>'X' 
            and SUBSTR(imm01,2,4) in ('M040','M041','M045') 
            and ta_imm009 ='Y'
            ) oga1 order by Oga01,Oga04
        """.format(**self.__dict__)
        return DBComector.executeQuery('tiptop-kv', sql)
        
    def getNI(self):
        sql = """
            SELECT DISTINCT Oga01,to_char(Oga02,'yyyy-mm-dd') OGA02,Oga04,occ02 
            FROM (
            select oga01,Oga02,Oga04,occ02 
            from KV.oga_file 
            left join KV.occ_file on oga04 = occ01
            where oga69 =TO_date('{oga69}','yyyy-mm-dd') 
            and oga41 in ('C10023','C10119')
            and (ogaconf <>'X' or (ogaconf ='Y' and OGA01 LIKE '__503%')) 
            and ogaud02 ='Y' 
            Union All 
            select imm01,imm02,ta_imm002,occ02 
            from KV.imm_file
            left join KV.occ_file on ta_imm002 = occ01 
            where immud13=TO_date('{oga69}','yyyy-mm-dd') 
            and ta_imm001 in ('C10023','C10119')
            and immconf <>'X' 
            and SUBSTR(imm01,2,4) in ('M040','M041','M045') 
            and ta_imm009 ='Y' 
            Union All 
            select oga01,Oga02,Oga04,occ02 from IMN_FILE
            LEFT JOIN IMM_FILE ON IMN01 = IMM01
            LEFT JOIN OGA_FILE ON IMNUD06 = OGA01
            left join KV.occ_file on oga04 = occ01
            WHERE
            IMNUD06 IS NOT NULL
            and immud13=TO_date('{oga69}','yyyy-mm-dd') 
            and ta_imm001 in ('C10023','C10119')
            and immconf <>'X' 
            and SUBSTR(imm01,2,4) in ('M040','M041','M045') 
            and ta_imm009 ='Y'
            ) oga1 order by Oga01,Oga04
        """.format(**self.__dict__)
        return DBComector.executeQuery('tiptop-kv', sql)

    def get2(self):
        sql = """
            SELECT Oga01,to_char(Oga02,'yyyy-mm-dd') OGA02,Oga04,occ02,imm03 
            FROM (
            select oga01,Oga02,Oga04,occ02,case when ogapost='Y' and ogaconf='Y' then 'Y' else '' end as imm03 
            from KV.oga_file 
            left join KV.occ_file on oga04 = occ01
            where oga69 =TO_date('{oga69}','yyyy-mm-dd') 
            and oga41 ='{oga41}' 
            and (ogaconf <>'X' or (ogaconf ='Y' and OGA01 LIKE '__503%')) 
            and ogaud02 ='Y' 
            Union All 
            select imm01,imm02,ta_imm002,occ02,imm03 
            from KV.imm_file
            left join KV.occ_file on ta_imm002 = occ01 
            where immud13=TO_date('{oga69}','yyyy-mm-dd') 
            and ta_imm001 = '{oga41}' 
            and immconf <>'X' 
            and SUBSTR(imm01,2,4) in ('M040','M041','M045') 
            and ta_imm009 ='Y' 
            ) oga1 order by Oga01,Oga04
        """.format(**self.__dict__)
        return DBComector.executeQuery('tiptop-kv', sql)
    def getship(self):
        sql = """
            SELECT Oga01,to_char(Oga02,'yyyy-mm-dd') OGA02,Oga04,occ02,imm03 
            FROM (
            select oga01,Oga02,Oga04,occ02,case when ogapost='Y' and ogaconf='Y' then 'Y' else '' end as imm03 
            from KV.oga_file 
            left join KV.occ_file on oga04 = occ01
            where oga69 =TO_date('{oga69}','yyyy-mm-dd') 
            and oga41 ='{oga41}' 
            and (ogaconf <>'X' or (ogaconf ='Y' and OGA01 LIKE '__503%')) 
            and ogaud02 in ('Y' ,'C'）
            Union All 
            select imm01,imm02,ta_imm002,occ02,imm03 
            from KV.imm_file
            left join KV.occ_file on ta_imm002 = occ01 
            where immud13=TO_date('{oga69}','yyyy-mm-dd') 
            and ta_imm001 = '{oga41}' 
            and immconf <>'X' 
            and SUBSTR(imm01,2,4) in ('M040','M041','M045') 
            and ta_imm009 in ('Y' ,'C'） 
            ) oga1 order by Oga01,Oga04
        """.format(**self.__dict__)
        return DBComector.executeQuery('tiptop-kv', sql)