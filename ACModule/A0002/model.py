from model import base
from DBConnect import DBComector

def TBIDList():
    
    sql = f"""
        select TBID,TBNAME from aacprofittbs
        order by tbid
    """
    return DBComector.executeQuery('BOOL', sql)


def ACNO(acnum):
    addsql="" 
    if acnum !=None and len(acnum)>0:
        addsql =" and acno like '" + acnum + "%'"
    sql = f"""
        select ACNO,ACNAME from aacno
        where  compid='A1'  {addsql}
        order by acno
    """

    return DBComector.executeQuery('BOOL', sql)
    

def PickMin(tbid):
    sql = f"""
        select ORDERSEQ,ITEMNAME,SEQNO,MSTATUS='' from aacprofit
    where tbid='{tbid}'
    order by ORDERSEQ
    """
    return DBComector.executeQuery('BOOL', sql)
    
def PickDetail(tbid,seqno):
    
    seqnum = '{' + str(seqno) +'}'
    sql = f"""
        select a.SORTNO,a.acno,acname,OSEQNO,STATUS='' from aacprofiti a
        left join aacno b on a.acno=b.acno
        where  tbid='{tbid}'
        and oseqno='{seqnum}'
        order by a.sortno
    """

    return DBComector.executeQuery('BOOL', sql)
    
def up_SQL(sqllist):
    DBComector.execMany('BOOL', sqllist )
    