import time, datetime
import logging

from model import base
from DBConnect import DBComector

programName = 'python'
log_filename = 'python-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')

def getKGSize(en):
    sql = f""" select * from wt.dbo.kgsize with (nolock)
    where behno='{en}'
    order by sn
    """
    logging.info(sql)
    return DBComector.executeQuery('KV-198', sql)

        

def up_KGSize(sqltemp,sqllist):
    DBComector.executeList('KV-198', sqltemp ,sqllist)
    
def up_KGSize1(sqllist):
    DBComector.exeList('KV-198', sqllist)
    
