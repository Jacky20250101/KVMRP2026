from model import base
from DBConnect import DBComector
from datetime import datetime
import logging
log_filename = 'python-'+ datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\Test\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')

def data():
    sql = """
    SELECT id,vtype,vtypename,CONVERT(varchar(100), Vtypedate, 23) Vtypedate,Vtypevalue FROM WF_PD_vtypedata 
    WHERE 
    status='Y' AND vtypedate BETWEEN GETDATE()-8 and GETDATE()+1 
    """
    return DBComector.executeQuery('BPM-KFI', sql)

def upData(id,Vtypevalue,updateuser):
    sql = f"""
    UPDATE WF_PD_vtypedata
    SET 
    Vtypevalue = '{Vtypevalue}',
    updateuser = '{updateuser}', 
    updatetime = GETDATE() 
    WHERE id = '{id}'
    """
    DBComector.executeSQL('BPM-KFI', sql)
    
def selcurcode():    
    sql = """ 
    SELECT  curcode,curdesc,exrate
    fROM  dbo.Aaccurrency with (nolock)      
    ORDER BY curcode  
    """
    return DBComector.executeQuery('KV-198', sql)
    
    
def apuquotlist():
    sql = """
    select top 1000 compid,puquotno,puquotref,dodt=convert(varchar(10),dodt,121),doby,vendno,duedt=convert(varchar(10),duedt,121),curcode,excrate,taxtype,taxrate,shiptono,shipaddr,remark,note1,note2,psum,ptax,ptot,osum,otax,otot,otaxchg,topurno,brej,bok,brec,crej,cok,crec,drej,dok,drec,erej,eok,erec,dook,tran1ok,tran2ok,tran3ok,totok,putype,tranfrom,deptno,createby,createdt,lasteditby,lasteditdt,trademode,paycode,connectman,createname,doname,vendname,shortname,shipto,pufrom,paydesc,bausage,reqno from dbo.apuquotheadref
    order by dodt desc
    """
    return DBComector.executeQuery('KV-198', sql)

def apuquotno(no):
    sql = f"""
    select top 1000 partno,partdesc,sizes='',oprice,qty,unit,osum from dbo.apuquoti
    where puquotno='{no}'
    order by sortno desc
    """
    return DBComector.executeQuery('KV-198', sql)

def odquoth(comp,date,edate):
    sql = f"""
    select dodt=convert(varchar(10),dodt,111),duedt=convert(varchar(10),duedt,111),doby,puquotno=odquotno,lname='',vendno=a.custno,vendname=custname,paynum=a.paycode,seltaxcode=a.taxtype
    ,selcurcode=a.curcode,tradeno=a.trademode,shiptono,lotaxchg=otaxchg,losum=osum,lotax=otax,lotot=otot,lpsum=psum,lptax=ptax,lptot =ptot,lremark=a.remark,paydesc
    from dbo.aodordquoth a with (nolock)
    left join dbo.aaccust b with (nolock) on a.custno=b.custno and a.compid=b.compid
    left join dbo.aodpayh d with (nolock) on a.paycode=d.paycode and a.compid=d.compid
    where a.compid='{comp}'
    and dodt >='{date} 00:00:00' and dodt <='{edate} 23:59:50'
    order by a.odquotno desc
    """
    logging.info(sql)
    return DBComector.executeQuery('KV', sql)
    
def getHead(comp,odno):
    sql = f"""
        select compname,d.compaddr,comtel=d.offtel1,comfax=d.fax,a.odquotno,a.taxtype,a.paycode,a.custno 
        , vendname = c.custname,  c.shipaddr, Tpsum = a.psum, Tosum = a.otot 
        , a.remark,  g.paydesc,dodt=convert(varchar(10),a.dodt,111),duedt=convert(varchar(10),a.duedt,111),vendtel=c.offtel1,vendfax=c.fax,vendmob=c.movetel,c.connectman,c.connaddr,addr=c.compaddr 
        ,dobyname=h.fname,c.offtel1,c.fax,c.connectman from aodordquoth a with (nolock) 
        left join dbo.aaccust c with(nolock) on  c.custno = a.custno 
        left join dbo.asycompany d with(nolock) on  d.compid = a.compid 
        left join dbo.asyuser h with(nolock) on a.doby = h.userno  and h.compid=a.compid 
        left join dbo.aodpayh g with(nolock) on g.paycode = c.paycode
        where a.compid='{comp}' and a.odquotno='{odno}' 
    """
    logging.info(sql)
    return DBComector.executeQuery('KV', sql)

def getDetail(comp,odno):
    sql = f"""
        select sortno, b.partno, b.partdesc, b.sizes, qty, b.oprice, b.osum, b.remark, b.unit, area2,areaname=pvalue from aodordquoth a with (nolock) 
        inner join dbo.aodordquoti b with(nolock) on  a.odquotno = b.odquotno 
        left join dbo.abaproddocu e with(nolock) on  e.partno = b.partno and e.compid=a.compid 
        left join dbo.abaparttype f with(nolock) on  f.parttype = e.parttype 
        left join  asypara i with(nolock) on i.parano = area2 and typeno='area'
        where a.compid='{comp}' and a.odquotno='{odno}' 
    """
    logging.info(sql)
    return DBComector.executeQuery('KV', sql)

def odquothlist(comp,billno):
    sql = f"""
    select dodt=convert(varchar(10),dodt,111),duedt=convert(varchar(10),duedt,111),doby,odquotno,lname='',custno=a.custno,custname=custname,a.paycode,a.taxtype
    ,selcurcode=a.curcode,tradeno=a.trademode,shiptono,lotaxchg=otaxchg,losum=CAST(osum AS DECIMAL(18,0)),lotax=CAST(otax AS DECIMAL(18,0)),lotot=CAST(otot AS DECIMAL(18,0)),lpsum=psum,lptax=ptax,lptot =ptot,lremark=a.remark,paydesc,taxdesc
    from dbo.aodordquoth a with (nolock)
    left join dbo.aaccust b with (nolock) on a.custno=b.custno and a.compid=b.compid
    left join dbo.aodpayh d with (nolock) on a.paycode=d.paycode and a.compid=d.compid
    left join dbo.abataxtype e with (nolock) on a.taxtype=e.taxtype 
    where a.compid='{comp}' and a.odquotno='{billno}' 

    """
    return DBComector.executeQuery('KV', sql)
    
def areainfo():    
    sql = f""" select parano,pvalue from asypara f with(nolock)  where typeno='area'  order by parano """
    return DBComector.executeQuery('KV', sql)
    
def odquoti(odno):
    sql = f"""
    select sortno,area=isnull(pvalue,''),partno,partdesc,sizes,qty,unit,oprice,osum,remark,flg='U',area2 from aodordquoti a with (nolock) 
    left join asypara f with(nolock) on f.parano = a.area2 and typeno='area' 
    WHERE  a.odquotno='{odno}' order by a.sortno 
    """
    return DBComector.executeQuery('KV', sql)

def apuquoti():
    sql = """
    select sortno,area=pvalue,partno,partdesc,sizes,qty,unit,oprice,osum,remark,flg='',area2 from aodordquoti a with (nolock) 
    left join  asypara f with(nolock) on f.parano = a.area2 and typeno='area' 
    WHERE  a.odquotno='{0}' order by a.sortno 

    """
    return DBComector.executeQuery('KV', sql)
    
  
def trademode():    
    sql = """ 
    select trademode,trademodedesc from dbo.aodtradeh with (nolock) order by trademode
    """
    return DBComector.executeQuery('KV-198', sql)

def seltaxcode():
    sql = """
    select taxtype,taxdesc from dbo.abataxtype with (nolock) order by taxtype
    
    """
    return DBComector.executeQuery('KV-198', sql)