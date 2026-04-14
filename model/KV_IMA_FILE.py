from model import base
from DBConnect import DBComector

class IMA_FILE():
    def __init__(self):
        self.IMA01 = str()
    def get(self):
        sql = """
            select * 
            from IMA_FILE 
            where 
            IMA01 = '{IMA01}'
        """.format(**self.__dict__)
        return DBComector.executeQuery('tiptop-kv', sql)