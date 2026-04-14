from model import base
from DBConnect import DBComector
class WorkSheet():
    def __init__(self):
        self.AID = str()

    def get(self):
        sql = """
            select WorkSheet.* from WorkSheet
            LEFT JOIN AccountWorkSheet on WSName = Name
            where
            AID = '{AID}'
        """.format(**self.__dict__)
        return DBComector.executeQuery('WS', sql)