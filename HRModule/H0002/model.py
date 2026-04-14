from model import base
from DBConnect import DBComector

def PROD(comp):
    
    sql = f""" 
        select  pers_no,b.c_desc,lastname,c_desc,in_date,birthday,conaddress1,out_date,a.dept_no,pid from apepersdocu a with (nolock) 
        left join apedept b on a.dept_no = b.dept_no
        where a.compid = '{comp}'
         order by pers_no
    """
    return DBComector.executeQuery('BOOL', sql)
    
def PRODDOCU(partno): 
    sql = f"""        
        select top 1 aout_date', .compid,partno,partdesc,shortdesc,epartdesc,mattype,sizes,unit,linprice,loutprice,remark8,remark1,prodtype,a.parttype,typedesc,stoped,seapartno from abaproddocu a with (nolock) 
                left join abaparttype b on a.parttype=b.parttype and a.compid = b.compid 
                WHERE  partno='{partno}'
    """
    return DBComector.executeQuery('BOOL', sql)

def depts(stype):
    
    sql = f"""
         select parttype=dept_no,typedesc=c_desc from apedept with (nolock) order by dept_no
    """

    return DBComector.executeQuery('BOOL', sql)

def insupdSQL(sql):
    DBComector.executeSQL('BOOL', sql)

def execMany(sqltemp,addlist):
    DBComector.execMany('BOOL', sqltemp,addlist)