from model import base
from DBConnect import DBComector

class SMD_FILE():
    def __init__(self):
        self.SMD01 = str()
        self.SMD03 = str()
    def get(self):
        sql = """
            select SMD03,SMD06 FROM SMD_FILE 
            where 
            SMD01='{SMD01}' 
            AND SMD03 ='{SMD03}' 
            and SMDACTI='Y' 
            """.format(**self.__dict__)
        return DBComector.executeQuery('tiptop-kv',sql)