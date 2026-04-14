from model import base
from DBConnect import DBComector

class SFH_FILE():
    def __init__(self):
        self.SFH01 = str()
        self.SFH02 = str()
        self.SFH03 = 3
        self.SFH04 = str()
        self.SFH05 = ' '
        self.SFH06 = str()
        self.SFH07 = str()
        self.SFH08 = str()
        self.SFH09 = ' '
        self.SFH10 = str()
        self.SFH11 = ' '
        self.SFH12 = ' '
        self.SFH13 = str()
        self.SFH14 = str()
        self.SFH15 = 0
        self.SFH16 = 0
        self.SFH17 = 0
        self.SFH18 = ' '
        self.SFH91 = ' '
        self.SFH92 = ' '
        self.SFHPLANT = str()
        self.SFHLEGAL = 'KV'

    def creat(self):
        sql = """
            insert into SFH_FILE (
            SFH01,SFH02,SFH03,SFH04,SFH05,SFH06,SFH07,SFH08,SFH09,SFH10,SFH11,SFH12,SFH13,SFH14,SFH15,SFH16,SFH17,SFH18,SFH91,SFH92,SFHPLANT,SFHLEGAL
            ) Values (
            '{SFH01}',to_date('{SFH02}', 'yyyy-mm-dd hh24:mi:ss'),{SFH03},'{SFH04}','{SFH05}',{SFH06},'{SFH07}',
            '{SFH08}','{SFH09}','{SFH10}','{SFH11}','{SFH12}','{SFH13}',{SFH14},{SFH15},{SFH16},{SFH17},'{SFH18}','{SFH91}','{SFH92}','{SFHPLANT}','{SFHLEGAL}'
            )
        """.format(**self.__dict__)
        DBComector.executeSQL('tiptop-kv', sql)

    def sumSFH06(self):
        sql = """
            select sum(SFH06) SFH06 from SFH_FILE where SFH01 = '{SFH01}'
        """.format(**self.__dict__)
        return DBComector.executeQuery('tiptop-kv', sql)