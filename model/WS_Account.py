from model import base
from DBConnect import DBComector

class Account():
    def __init__(self):
        self.ID = str()
        self.Code = str()

    def get(self):
        sql = """
                select * from Account 
                where WorkSheet = 'Y' 
                AND Code in ({Code})
                """.format(**self.__dict__)
        return DBComector.executeQuery('WS', sql)