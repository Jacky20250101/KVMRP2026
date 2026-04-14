from model import base
from DBConnect import DBComector

class GEN_FILE():
    def __init__(self):
        self.GEN01 = str()

    def get(self,GEN01):
        self.GEN01 = GEN01
        sql = """
            select GEN01,GEN02 from KV.GEN_FILE 
            where
            GEN01 = '{GEN01}' 
        """.format(**self.__dict__)
        return DBComector.executeQuery('tiptop-kv', sql)