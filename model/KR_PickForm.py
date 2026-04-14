from model import base
from DBConnect import DBComector

class PickForm():
    def __init__(self):
        self.PF01 = str()
        self.PF02 = str()

    def get(self):
        sql = """
                select * from PickForm 
                where PF02 = '{PF02}' 
                """.format(**self.__dict__)
        return DBComector.executeQuery('KV', sql)

    def get2(self):
        sql = """
            select PF01,PF02 from PickForm  
            """.format(**self.__dict__)
        return DBComector.executeQuery2('KV', sql)