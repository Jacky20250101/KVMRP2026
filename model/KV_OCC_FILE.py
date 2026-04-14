from model import base
from DBConnect import DBComector

class OCC_FILE():
    def __init__(self):
        self.OCC01 = str()

    def get(self,OCC01):
        self.OCC01 = OCC01
        sql = """
            select OCC01,OCC02,OCC241,OCC261 from KV.OCC_FILE 
            where
            OCC01 = '{OCC01}' 
        """.format(**self.__dict__)
        return DBComector.executeQuery('tiptop-kv', sql)