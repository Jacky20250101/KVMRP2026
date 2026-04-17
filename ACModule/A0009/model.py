from model import base
from DBConnect import DBComector
import logging, datetime
programName = 'A0009'
log_filename = 'APIScan-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\2026\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')
                        

def ACPPList(comp):
    
    sql = f"""
        select lsno,refno,a.serno,sbdt,vendno=a.custno,vendname=a.remark,psum= CAST(ROUND(psum,0) AS INT),ptax= CAST(ROUND(ptax,0) AS INT) ,ptot= CAST(ROUND(ptot,0) AS INT) ,dodt=convert(varchar(10),a.dodt,121) 
        ,a.taxtype ,ptype=case when deldate <>'' then '作廢' else '' end from acpoutref a 
                left join acpcpfs c on refty='out' and c.fsno=a.fsno where a.compid='{comp}'  order by refno

    """
    return DBComector.executeQuery('BOOL', sql)


def ACNO(comp):
    addsql="" 
    acnum =""

    sql = f"""
        select ACNO,ACNAME,dctype,dcname=case when dctype='1' then '借' else '貸' end from aacno
        where compid='{comp}' 
        order by acno
    """
    return DBComector.executeQuery('BOOL', sql)

    
def getcpfs(cptype):
    sql = f"""
    select fsno,fs=fsno+' '+fs from acpcpfs where refty='{cptype}' order by fsno
    """
    return DBComector.executeQuery('BOOL', sql)
    
def PickMin(comp,tbid):
    sql = f"""
        
    select a.sortno,a.acno, acname,a.dctype,a.dctype ,dcname = case when a.dctype='1' then '借' else '貸' end,projectno=isnull(projectno,''),projectname=isnull(projectname,''), a.pdebit,a.pcredit,a.Remark,seqno,MSTATUS='' from aaccpi a with (nolock)
    left join aaccpp d with (nolock) on d.cpno= a.cpno
    left join aacno b with (nolock) on a.acno=b.acno and d.compid=b.compid
    left join aacproject c  with (nolock) on a.persno=c.projectno
    where a.cpno='{tbid}' and d.compid='{comp}'
    order by a.sortno
    """

    return DBComector.executeQuery('BOOL', sql)
    
def PickDetail(tbid,seqno):
    
    seqnum = '{' + str(seqno) +'}'
    sql = f"""
        select a.SORTNO,a.ACNO,ACNAME,OSEQNO,STATUS='' from aacrptzci a
        left join aacno b on a.acno=b.acno
        where  tbid='{tbid}'
        and oseqno='{seqnum}'
        order by a.sortno
    """

    return DBComector.executeQuery('BOOL', sql)
    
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

def execSQLlist(sqllist):
    for sql in sqllist:
        logging.info(sql)
        DBComector.executeSQL('BOOL', sql )
    