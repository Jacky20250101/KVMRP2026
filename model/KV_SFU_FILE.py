from model import base
from DBConnect import DBComector

class SFU_FILE():
    def __init__(self):
        self.SFU00 = str()
        self.SFU01 = str()
        self.SFU02 = str()
        self.SFU04 = str()
        self.SFUPOST = str()  # 過帳
        self.SFUUSER = str()
        self.SFUGRUP = str()
        self.SFUMODU = str()
        self.SFUDATE = str()
        self.SFUCONF = str()  # 確認
        self.SFU14 = str()
        self.SFUPLANT = str()
        self.SFULEGAL = str()
        self.SFUORIU = str()
        self.SFUORIG = str()
        self.SFU15 = str()  # 狀態
        self.SFU16 = str()
        self.SFUMKSG = str()
        self.SFUUD02 = str()
        self.SFUUD03 = str()

    def get_maxSFU01(self):
        sql = """
            select MAX(SFU01) SFU01 FROM SFU_FILE where SFU01 like '""" + self.SFU01 + """%'
        """
        return DBComector.executeQuery('tiptop-kv', sql)
    def creat(self):
        sql = """
            insert into SFU_FILE (SFU00,SFU01,SFU02,SFU04,SFUPOST,SFUUSER,SFUGRUP,SFUMODU,SFUDATE,SFUCONF,SFU14,SFUPLANT,SFULEGAL,SFUORIU,SFUORIG,SFU15,SFU16,SFUMKSG,SFUUD02,SFUUD03,SFUUD13) 
            values ('{SFU00}','{SFU01}',to_date('{SFU02}', 'yyyy-mm-dd hh24:mi:ss'),'{SFU04}',
            '{SFUPOST}','{SFUUSER}','{SFUGRUP}','{SFUMODU}',to_date('{SFUDATE}', 'yyyy-mm-dd hh24:mi:ss'),
            '{SFUCONF}',to_date('{SFU14}', 'yyyy-mm-dd hh24:mi:ss'),'{SFUPLANT}','{SFULEGAL}','{SFUORIU}',
            '{SFUORIG}','{SFU15}','{SFU16}','{SFUMKSG}','{SFUUD02}','{SFUUD03}',sysdate)
        """.format(**self.__dict__)
        DBComector.executeSQL('tiptop-kv', sql)

    def unlock(self):
        sql = """
            update SFU_FILE 
            set SFUUD03 = '{SFUUD03}'
            where
            SFU01 = '{SFU01}'
        """.format(**self.__dict__)
        DBComector.executeSQL('tiptop-kv',sql)