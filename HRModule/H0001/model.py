from model import base
from DBConnect import DBComector

def PROD(comp):
    
    sql = f""" select partno=a.dept_no,partdesc=c_desc,head_dept,lastname,header from apedept a with (nolock)
    left join apepersdocu b on a.header = pers_no
    where a.compid='{comp}' order by a.dept_no """
    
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

def insupdSQL(sql):
    DBComector.executeSQL('BOOL', sql)
