from model import base
from DBConnect import DBComector

class IMM_FILE():
    def __init__(self):
        self.IMM01 = str()
        self.TA_IMM009 = str()

    def up_IMM09(self,IMM01,TA_IMM009):
        self.IMM01 = IMM01
        self.TA_IMM009 = TA_IMM009
        sql = """
            update KV.imm_file set TA_IMM009 = '{TA_IMM009}'
            where IMM01 = '{IMM01}'
        """.format(**self.__dict__)
        DBComector.executeSQL('tiptop-kv', sql)

    def get(self,IMM01):
        self.IMM01 = IMM01
        sql = """
            select * from KV.imm_file 
            where
            IMM01 = '{IMM01}' 
        """.format(**self.__dict__)
        return DBComector.executeQuery('tiptop-kv', sql)