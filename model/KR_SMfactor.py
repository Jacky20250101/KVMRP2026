from model import base
from DBConnect import DBComector

class SMfactor():
    def __init__(self):
        self.barcode_en = str()
        self.behno = str()
        self.beh0 = str()
    def get(self):
        sql = """
        select * from SMfactor 
        where status = 'Y' 
        and barcode_en in ({barcode_en})
        """.format(**self.__dict__)
        return DBComector.executeQuery('KV',sql)
    
    def getself(self):
        sql = """
        select * from SMfactor 
        where status = 'Y' 
        and barcode_en in ({barcode_en})
        --and barcode_en <>'I'
        order by case when barcode_en='{behno}' then 0 when barcode_en='{beh0}' then 1 else 2 end
        """.format(**self.__dict__)
        return DBComector.executeQuery('KV',sql)
        
    def upUser(self):
        sql = f"""
            update Users set ip ='{self.beh0}'
            where id='{self.Account}'
        """
        DBComector.executeSQL('KV', sql)
        
    def get2(self):
        sql = """
        select * from SMfactor 
        where status = 'Y' 
        """
        return DBComector.executeQuery2('KV',sql)

    def get_en(self):
        sql = """
        select * from SMfactor 
        where status = 'Y' 
        and barcode_en = '{barcode_en}'
        """.format(**self.__dict__)
        return DBComector.executeQuery('KV',sql)

    def get_en2(self,en):
        sql=f"""
            select * from SMfactor
            where
            en = '{en}'
        """
        return DBComector.executeQuery('KV',sql)
        
    def GetBehno(self):
        sql = """
                    select [id],Cname,Beh_no from Users 
                    where 
                    [id] = '{Account}'
                """.format(**self.__dict__)
        ls = DBComector.executeQuery('KV', sql)
        operation = ls[0]['Beh_no'].split(',')
        return operation
        
    def getf(self):
        sql = """
        select FA_no,FA_sname=replace(FA_sname,'-c',''),barcode_en  from SMfactor 
        where status = 'Y' and barcode_en <>'N'
        and barcode_en in ({barcode_en})
        order by case when barcode_en='{behno}' then 0 else 1 end
        """.format(**self.__dict__)
        return DBComector.executeQuery('KV',sql) 