from model import base
from DBConnect import DBComector

class GED_FILE():
    def __init__(self):
        self.GED01 = str()

    def get(self,GED01):
        self.GED01 = GED01
        sql = """
            select GED01,GED02 from KV.GED_FILE 
            where
            GED01 = '{GED01}' 
        """.format(**self.__dict__)
        return DBComector.executeQuery('tiptop-kv', sql)