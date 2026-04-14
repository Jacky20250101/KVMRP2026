from model import base
from DBConnect import DBComector
import logging, datetime
programName = 'API'
log_filename = 'APIScan-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\Test\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')
                        
def PROD(comp):
    
    sql = f""" 
      select custno,country,stoped=case when stoped=1 then '停用' else '' end ,shortname,custclass,offtel1,offtel2,fax,isdn,movetel,calltel,boss,connectman,connectman2
    ,a.daynum,serno,busicode,regioncode,sellerno,a.taxtype,tax,accutday,ddrec,salerate,curcode,acno3,acno2,acno,bankacno,compaddr,connaddr,connaddr2,shipaddr,email,homepage,shipremark,remark1,remark2,remark3,lastconndate,postid
    ,facno,dook,trademode,a.paycode,mainacno,setid,tranid,zgacno,taxdesc
    from aaccust a
    left join  aodpayh b with (nolock) on b.paycode=a.paycode 
    left join  abataxtype c with (nolock) on c.taxtype=a.taxtype 
    where a.compid='{comp}'
    order by custno
    """
    
    return DBComector.executeQuery('BOOL', sql)
    
    
def PRODDOCU(comp,custno):
    sql = f"""
        select custno,country,stoped,monthtran,custname,ecustname,shortname,custclass,offtel1,offtel2,fax,isdn,movetel,calltel,boss,connectman,connectman2
    ,a.daynum,serno,busicode,regioncode,sellerno,a.taxtype,tax,accutday,ddrec,salerate,curcode,acno3,acno2,acno,bankacno,compaddr,connaddr,connaddr2,shipaddr,email,homepage,shipremark,remark1,remark2,remark3,lastconndate,postid
    ,facno,dook,trademode,a.paycode,mainacno,setid,tranid,zgacno,taxdesc
    from aaccust a
    left join  aodpayh b with (nolock) on b.paycode=a.paycode 
    left join  abataxtype c with (nolock) on c.taxtype=a.taxtype 
    where a.compid='{comp}' and a.custno='{custno}'
    
    """
    logging.info(sql)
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
