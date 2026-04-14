from model import base
from DBConnect import DBComector

class BMM_FILE():
    def __init__(self,group=str(),CF=str(),TF=str()):
        self.group = group
        self.CF = CF
        self.TF = TF
        self.BMM01 = str()
        self.PLANT = str()

    def get_V(self):
        sql = """
            select 
            BMM03,IMA02,
            '{group}'||case when substr(ta_ima010,1,1) = 'C' then '{CF}' end||case when substr(ta_ima010,2,1) = 'T' then '{TF}' end en,
             0 amount
             from V_BMM_FILE_IMF 
            WHERE 1=1
            and COUNTS = '0' 
            and BMM01 = '{BMM01}' 
            and PLANT = '{PLANT}' 
        """.format(**self.__dict__)
        return DBComector.executeQuery('tiptop-kv', sql)