from model import base
from DBConnect import DBComector
import logging, datetime
programName = 'A0006'
log_filename = 'APIScan-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\2026\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')
                        

def ACPPList(comp):
    
    sql = f"""
        select outchkno,sumprice,a.vendno,vendname=shortname,indt =convert(varchar(10), indt,121),duedt,haveprned
    ,recdt=convert(varchar(10), recdt,121),duedays,a.bankacno,a.remark,chktype= case when chktype='1' then '兌現' else '' end,e.bankcode
    ,a.remark, f.remark AS bankdesc,cpno from compdata2409.dbo.aacoutche a 
                    left join compdata2409.dbo.aacvend b on a.vendno = b.vendno and a.compid = b.compid 
                    left join compdata2409.dbo.aacBrBsChkop d on refno=outchkno and a.compid=d.compid 
                     LEFT OUTER JOIN compdata2409.dbo.aacBrBsChk e ON d.f_no = e.f_no  and a.compid=e.compid
                     LEFT OUTER JOIN compdata2409.dbo.CompanyBank f ON f.Bankcode = e.bankcode and a.compid=f.compid
                 where a.compid='{comp}'
                 order by outchkno desc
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

    
def PJlist(comp):
    sql = f"""
    select ACNO=projectno,ACNAME=projectname from aacProject where compid='{comp}' order by projectno
    """
    return DBComector.executeQuery('BOOL', sql)
    
def PickMin(comp,tbid):
    sql = f"""
        
     select outchkno,sumprice,a.vendno,vendname=shortname,indt =convert(varchar(10), indt,121),duedt,haveprned
    ,recdt=convert(varchar(10), recdt,121),duedays,a.bankacno,a.remark,chktype,chkdesc= case when chktype='1' then '兌現' else '' end,e.bankcode
    ,outdt=convert(varchar(10), outdt,121)
    ,a.remark, f.remark AS bankdesc,cpno  from compdata2409.dbo.aacoutche a 
                    left join compdata2409.dbo.aacvend b on a.vendno = b.vendno and a.compid = b.compid 
                    left join compdata2409.dbo.aacBrBsChkop d on refno=outchkno and a.compid=d.compid 
                     LEFT OUTER JOIN compdata2409.dbo.aacBrBsChk e ON d.f_no = e.f_no  and a.compid=e.compid
                     LEFT OUTER JOIN compdata2409.dbo.CompanyBank f ON f.Bankcode = e.bankcode and a.compid=f.compid
    where a.outchkno='{tbid}' and a.compid='{comp}'
    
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
    