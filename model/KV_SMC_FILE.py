from model import base
from DBConnect import DBComector

class SMC_FILE():
    def __init__(self):
        self.SMC01 = str()
        self.SMC02 = str()

    def get(self):
        sql = """
            select SMC03,SMC04 FROM SMC_FILE 
            where 
            SMC01='{SMC01}' 
            AND SMC02 ='{SMC02}'
        """.format(**self.__dict__)
        return DBComector.executeQuery('tiptop-kv',sql)