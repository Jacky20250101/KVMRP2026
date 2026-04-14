from model import base
from DBConnect import DBComector

class OAC_FILE():
    def __init__(self):
        self.OAC01 = str()

    def get(self,OAC01):
        self.OAC01 = OAC01
        sql = """
            select OAC01,OAC02 from KV.OAC_FILE 
            where
            OAC01 = '{OAC01}' 
        """.format(**self.__dict__)
        return DBComector.executeQuery('tiptop-kv', sql)