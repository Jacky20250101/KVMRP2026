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
        sql = f""" select wType,sn,[Kg-155],[Kg-160],[Kg-165],[Kg-170],[Kg-175],[Kg-180],[Kg-185],[Kg-190],[Kg-195],[Kg-200],[Kg-205],[Kg-210],[Kg-215],[Kg-220],[Kg-225],[Kg-230],[Kg-235],[Kg-240],[Kg-245],WetSum=0 
        from wt.dbo.kgsize 
        where behno='{en}'
        order by sn
        """
        
        return DBComector.executeQuery('KV-198', sql)

def getOutput(PRdate,en,Cerf):
        sql = f""" select [PRDate],[Cerf],[Behno] from wt.dbo.ProdOutput with(nolock) 
        where behno='{en}'
        and PRdate='{PRdate}'
        and Cerf='{Cerf}'
        """
        return DBComector.executeQuery('KV-198', sql)

def getCar(PRdate,en,Cerf):
        sql = f""" select [PRDate],[Cerf],[Behno] from wt.dbo.carinput with(nolock) 
        where behno='{en}'
        and PRdate='{PRdate}'
        and Cerf='{Cerf}'
        """
        return DBComector.executeQuery('KV-198', sql)

        

def up_KGSize(sqltemp,sqllist):
    DBComector.executeList('KV-198', sqltemp ,sqllist)
    
def up_KGSize1(sqllist):
    DBComector.exeList('KV-198', sqllist)
    
