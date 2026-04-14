from model import base
from DBConnect import DBComector

class OGA_FILE():

    def __init__(self):
        self.OGA01 = str()
        self.OGAUD02 = str()

    def up_OGAUD02(self,OGA01,OGAUD02):
        self.OGA01 = OGA01
        self.OGAUD02 = OGAUD02
        sql = """
        update KV.oga_file set OGAUD02 = '{OGAUD02}' 
        where OGA01 = '{OGA01}' 
        """.format(**self.__dict__)
        DBComector.executeSQL('tiptop-kv', sql)
    def get(self,OGA01):
        self.OGA01 = OGA01
        sql = """
            select OGA_FILE.* from KV.OGA_FILE 
            where
            OGA01 = '{OGA01}' 
        """.format(**self.__dict__)
        return DBComector.executeQuery('tiptop-kv', sql)
