from model import base
from DBConnect import DBComector

def ACPPList():
    
    sql = f"""
        select cpno,pdebit=round(pdebit,0) ,pcredit=round(pcredit,0),remark,dodt=convert(varchar(10),dodt,121) from aaccpp
		order by dodt desc
    """
    return DBComector.executeQuery('KV', sql)


def ACNO(acnum):
    addsql="" 
    if acnum !=None and len(acnum)>0:
        addsql =" and acno like '" + acnum + "%'"
    sql = f"""
        select ACNO,ACNAME,dctype,dcname=case when dctype='1' then '借' else '貸' end from aacno
        where 1=1  {addsql}
        order by acno
    """

    return DBComector.executeQuery('KV', sql)
    
def PickMin(tbid):
    sql = f"""
        
    select a.sortno,a.acno, acname,a.dctype,a.dctype ,dcname = case when a.dctype='1' then '借' else '貸' end, a.pdebit,a.pcredit,a.Remark from aaccpi a with (nolock)
    left join aacno b with (nolock) on a.acno=b.acno
    order by a.sortno
    """

    return DBComector.executeQuery('KV', sql)
    
def PickDetail(tbid,seqno):
    
    seqnum = '{' + str(seqno) +'}'
    sql = f"""
        select a.SORTNO,a.ACNO,ACNAME,OSEQNO,STATUS='' from aacrptzci a
        left join aacno b on a.acno=b.acno
        where  tbid='{tbid}'
        and oseqno='{seqnum}'
        order by a.sortno
    """

    return DBComector.executeQuery('KV', sql)
    
def PickMin01(cpno):
    sql = f"""
        select sortno ,a.acno,acname,a.dctype, 
        Case when a.dctype = '1' then '借' else '貸' end as dcname,
        pdebit , pcredit,a.Remark ,a.cpno ,a.seqno from aaccpi a with(nolock) 
        left join aacno b with(nolock) on a.acno = b.acno 
         where a.cpno='{cpno}' order by sortno 
    """

    return DBComector.executeQuery('KV', sql)
    
def PickDetail01(tbid,seqno):
    
    seqnum = '{' + str(seqno) +'}'
    sql = f"""
        select a.SORTNO,a.ACNO,ACNAME,OSEQNO,STATUS='' from aacrptzci a
        left join aacno b on a.acno=b.acno
        where  tbid='{tbid}'
        and oseqno='{seqnum}'
        order by a.sortno
    """

    return DBComector.executeQuery('KV', sql)
    
def up_SQL(sqltemp,sqllist):
    DBComector.executeList('KV-198', sqltemp ,sqllist)
    