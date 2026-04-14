from model import base
from DBConnect import DBComector

def PROD(comp):
    
    sql = f""" select partno,partdesc,sizes,unit from abaproddocu with (nolock) where compid='{comp}' order by partno """
    
    return DBComector.executeQuery('BOOL', sql)
    
    
def PRODDOCU(partno):
    sql = f"""
        select top 1 a.compid,partno,partdesc,shortdesc,epartdesc,mattype,sizes,unit,linprice,loutprice,remark8,remark1,prodtype,a.parttype,typedesc,stoped,seapartno from abaproddocu a with (nolock) 
                left join abaparttype b on a.parttype=b.parttype and a.compid = b.compid 
                WHERE  partno='{partno}'
    """
    return DBComector.executeQuery('BOOL', sql)

def parttype(stype):
    
    sql = f"""
         select parttype,typedesc from abaparttype with (nolock) order by parttype
    """
    if stype=="unit": 
        sql = f""" select parttype=unitno,typedesc=unitdesc from abaunit order by unitno """
     
    
    return DBComector.executeQuery('BOOL', sql)

def taxtype():
    
    sql = f"""
         select taxtype, taxdesc from abataxtype
    
    """
    
    return DBComector.executeQuery('BOOL', sql)
    
def insupdSQL(sql):
    DBComector.executeSQL('BOOL', sql)

def execMany(sqltemp,addlist):
    DBComector.execMany('BOOL', sqltemp,addlist)