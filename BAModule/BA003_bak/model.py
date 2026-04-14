from model import base
from DBConnect import DBComector

def TBIDList():
    
    sql = f"""
        select TBID from aacrptzch
        group by tbid
        order by tbid
    """
    return DBComector.executeQuery('KV-198', sql)
    
def ACPPList():
    
    sql = f"""
        select cpno,pdebit,pcredit,remark,dodt=convert(varchar(19),dodt,121) from aaccpp
		order by dodt desc
    """
    return DBComector.executeQuery('KV-198', sql)


def ACNO(acnum):
    addsql="" 
    if acnum !=None and len(acnum)>0:
        addsql =" and acno like '" + acnum + "%'"
    sql = f"""
        select ACNO,ACNAME from aacno
        where  1=1  {addsql}
        order by acno
    """

    return DBComector.executeQuery('KV-198', sql)

def PickMin(tbid):
    sql = f"""
        select ORDERSEQ,ITEMNAME,SEQNO,MSTATUS='' from aacrptzch
    where tbid='{tbid}'
    order by ORDERSEQ
    """

    return DBComector.executeQuery('KV-198', sql)
    
def PickDetail(tbid,seqno):
    
    seqnum = '{' + str(seqno) +'}'
    sql = f"""
        select a.SORTNO,a.ACNO,ACNAME,OSEQNO,STATUS='' from aacrptzci a
        left join aacno b on a.acno=b.acno
        where  tbid='{tbid}'
        and oseqno='{seqnum}'
        order by a.sortno
    """

    return DBComector.executeQuery('KV-198', sql)
    
def PickMin01(cpno):
    sql = f"""
        select sortno ,a.acno,acname,a.dctype, 
        Case when a.dctype = '1' then '借' else '貸' end as dcname,
        pdebit , pcredit,a.Remark ,a.cpno ,a.seqno from aaccpi a with(nolock) 
        left join aacno b with(nolock) on a.acno = b.acno 
         where a.cpno='{cpno}' order by sortno 
    """

    return DBComector.executeQuery('KV-198', sql)
    
def PickDetail01(tbid,seqno):
    
    seqnum = '{' + str(seqno) +'}'
    sql = f"""
        select a.SORTNO,a.ACNO,ACNAME,OSEQNO,STATUS='' from aacrptzci a
        left join aacno b on a.acno=b.acno
        where  tbid='{tbid}'
        and oseqno='{seqnum}'
        order by a.sortno
    """

    return DBComector.executeQuery('KV-198', sql)
    
def up_SQL(sqltemp,sqllist):
    DBComector.executeList('KV-198', sqltemp ,sqllist)
    