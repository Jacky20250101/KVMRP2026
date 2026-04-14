from model import base
from DBConnect import DBComector
import logging
from datetime import datetime

programName = 'python'
log_filename = 'python-'+ datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\Test\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')

def get_Product_H():
    sql = """
        select PN ph01,SName ph02,FixedWeight ph03,Days,(
        select PN PN_1 from Product P2
        where
        substring(PN,2,6) = substring(P1.PN,2,6)
        and substring(PN,1,1) = '1'
        and PackageCode = '1A'
        and not FixedWeight =  0
        ) ph04 from Product P1
        where
        PackageCode = '1H'
        and not FixedWeight =  0
    """
    return DBComector.executeQuery('WS', sql)

def getformnum(cpno):
    sql = "EXEC asyseqnoget_sp ?,?"
    add = (cpno, '')
    return  DBComector.execSP('KV',sql,add)
    
def compformno(cpno,comp):
    sql = "EXEC asyseqnocompid_sp ?,? ,?"
    add = (cpno, '',comp)
    return  DBComector.execSP('KV',sql,add)
    #logging.info(sql)
    #return list()
    #return DBComector.executeQuery('KV', sql)
def getunit():
    sql ="select unitno,unitdesc=unitno +' ' +unitdesc from abaunit with(nolock) order by unitno "
    return DBComector.executeQuery('KV', sql)
    
def partinfo():
    sql ="select partno,partdesc,sizes,unit,linprice,loutprice from abaproddocu f with(nolock)  order by partno "
    return DBComector.executeQuery('KV', sql)
    
def getcomp():
    sql ="select compid,compname from asycompany order by compid "
    return DBComector.executeQuery('KV', sql)