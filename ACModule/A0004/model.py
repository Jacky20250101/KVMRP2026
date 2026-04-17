from model import base
from DBConnect import DBComector
import logging, datetime
programName = 'A0001'
log_filename = 'APIScan-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\2026\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')
                        

def ACPPList(comp):
    
    sql = f"""
        select cpno,pdebit=CAST(ROUND(pdebit,0) AS INT) ,pcredit=CAST(ROUND(pcredit,0) AS INT),remark,dodt=convert(varchar(10),dodt,121) from aaccpp
        where compid='{comp}'
		order by dodt desc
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
        
    select a.sortno,a.acno, acname,a.dctype,a.dctype ,dcname = case when a.dctype='1' then '借' else '貸' end,projectno=isnull(projectno,''),projectname=isnull(projectname,''), a.pdebit,a.pcredit,a.Remark,seqno,MSTATUS='' from aaccpi a with (nolock)
    left join aaccpp d with (nolock) on d.cpno= a.cpno
    left join aacno b with (nolock) on a.acno=b.acno and d.compid=b.compid
    left join aacproject c  with (nolock) on a.persno=c.projectno
    where a.cpno='{tbid}' and d.compid='{comp}'
    order by a.sortno
    """

    return DBComector.executeQuery('BOOL', sql)

def getcplist(comp,cpno):
    sql = f"""
        SELECT pp.cpno,pp.invno,pp.volno,v.voldesc,pp.pages,pp.custno,pp.vendno,pp.reftype,pp.refno,pp.pdebit AS totpdebit
        ,pp.pcredit AS totpcredit,pp.pbalance AS totpbalance,pp.doby,u1.lname AS doname,dodt=convert(varchar(10),pp.dodt,121)
        , pp.dodt,pp.chkby,u2.lname AS chkname
        ,pp.chkdt,pp.verby,u3.lname AS vername,pp.verdt,pp.cptype,pp.createby,pp.createdt,u4.lname AS crename,pi.seqno
        ,pi.acno,n.acname,pi.dctype,pi.pdebit,pi.pcredit,pi.odebit,pi.ocredit,pi.remark,pi.chkno,pi.mid,pi.qty,pi.price
        ,pi.curcode,pi.exrate,pi.partno,pi.sortno,pp.dook,pp.remark AS note,c.compname,c.ename,c.compaddr,c.offtel2
        ,c.fax2,n.dctype AS aacnodctype,pp.haveprned,pi.lcno FROM dbo.aaccpp pp 
                INNER JOIN dbo.aaccpi pi ON pp.cpno = pi.cpno 
               LEFT JOIN dbo.aacvol v   ON pp.volno = v.volno 
                LEFT JOIN dbo.aacno n ON pi.acno = n.acno and n.compid=pp.compid 
                LEFT JOIN dbo.asyUser u1 ON pp.doby = u1.userno and u1.compid=pp.compid 
                LEFT JOIN dbo.asyUser u2 ON pp.chkby = u2.userno and u2.compid=pp.compid 
                LEFT JOIN dbo.asyUser u3 ON pp.verby = u3.userno and u3.compid=pp.compid 
                LEFT JOIN dbo.asyUser u4 ON pp.createby = u4.userno and u4.compid=pp.compid 
                LEFT JOIN  dbo.asycompany c on pp.compid=c.compid 
                where pp.compid='{comp}' and pp.cpno='{cpno}' order by pi.sortno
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

def execSQLlist_safe(sqllist):
    """執行參數化 SQL"""
    for sql, params in sqllist:
        logging.info(f"SQL: {sql}, Params: {params}")
        DBComector.executeSQL('BOOL', sql, params)

def execSQLlist(sqllist):
    for sql in sqllist:
        logging.info(sql)
        DBComector.executeSQL('BOOL', sql )
    for item in sqllist:
        if isinstance(item, tuple) and len(item) == 2:
            sql_template, params = item
            logging.info(f"Executing SQL: {sql_template} with params: {params}")
            DBComector.executeSQL('BOOL', sql_template, params)
        else:
            sql = item # Fallback for non-parameterized SQL, though discouraged for security
            logging.info(f"Executing SQL: {sql} (no params)")
            DBComector.executeSQL('BOOL', sql)
    