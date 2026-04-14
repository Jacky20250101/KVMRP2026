from model import base
from DBConnect import DBComector

class SFV_FILE():
    def __init__(self):
        self.SFV01 = str()
        self.SFV03 = str()
        self.SFV11 = str()
        self.SFV04 = str()
        self.SFV05 = str()
        self.SFV06 = str()
        self.SFV07 = str()
        self.SFV08 = str()
        self.SFV09 = str()
        self.SFV33 = str()
        self.SFV35 = str()
        self.SFV30 = str()
        self.SFV32 = str()
        self.SFV34 = str()
        self.SFV16 = str()
        self.SFVPLANT = str()
        self.SFVLEGAL = str()

    def creat(self):
        sql = """
            insert into Sfv_file (SFV01,SFV03,SFV11,SFV04,SFV05,SFV06,SFV07,SFV08,SFV09,SFV33,SFV35,SFV30,SFV32,SFV34,SFV16,SFVPLANT,SFVLEGAL,SFVUD02) 
            Values ('{SFV01}','{SFV03}','{SFV11}','{SFV04}','{SFV05}','{SFV06}','{SFV07}',
            '{SFV08}','{SFV09}','{SFV33}','{SFV35}','{SFV30}','{SFV32}','{SFV34}','{SFV16}','{SFVPLANT}','{SFVLEGAL}','1A')
            """.format(**self.__dict__)
        print(DBComector.executeSQL2('tiptop-kv', sql))

    def creat2(self, add):
        sql = """
            insert into Sfv_file (SFV01,SFV03,SFV11,SFV04,SFV05,SFV06,SFV07,SFV08,SFV09,SFV33,SFV35,SFV30,SFV32,SFV34,SFV16,SFVPLANT,SFVLEGAL,SFVUD02) 
            Values (:SFV01,:SFV03,:SFV11,:SFV04,:SFV05,:SFV06,:SFV07,:SFV08,:SFV09,:SFV33,:SFV35,:SFV30,:SFV32,:SFV34,:SFV16,:SFVPLANT,:SFVLEGAL,'1A')
        """
        DBComector.executeSQL2('tiptop-kv', sql, add)