from model import base
from model import KV_BMM_FILE
from DBConnect import DBComector
import json, threading, time, datetime
import logging

log_filename = 'APIScan-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\pythontest\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')
import json, threading, time, datetime
import logging

class BMM_FILE_DAO(KV_BMM_FILE.BMM_FILE):
    def __init__(self,group,CF,TF):
        super().__init__(group=group,CF=CF,TF=TF)

    def get_V(self):
        sql = """
            select 
            BMM03,IMA02,
            '{group}'||case when substr(ta_ima010,1,1) = 'C' then '{CF}' end||case when substr(ta_ima010,2,1) = 'T' then '{TF}' end EN,
             0 amount,ima25
             from V_BMM_FILE_IMF 
            WHERE 1=1
            and COUNTS = '0' 
            and BMM01 = '{BMM01}' 
            and PLANT = '{PLANT}' 
        """.format(**self.__dict__)
        return DBComector.executeQuery('tiptop-kv', sql)
        

