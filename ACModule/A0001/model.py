from model import base
from DBConnect import DBComector

def ACCNOList(comp):
    #row.Balanceno,row.Bname,row.PLno,row.Pname
    sql = f""" select ACNO, ACNAME,a.ACTPNO, ACTPDESC, DCTYPE=case when a.DCTYPE ='1' then '借' else '貸' end,Pname=PLName,Bname=BalanceName,a.PLno,a.Balanceno from dbo.aacno a with (nolock)
        inner join dbo.aactype b with (nolock) on a.actpno=b.actpno
        left join dbo.PLtype c with (nolock) on a.plno=c.PLno
		left join dbo.Balancetype d with (nolock) on a.Balanceno =d.Balanceno
      where a.compid='{comp}'
      order by a.acno """
    
    return DBComector.executeQuery('BOOL', sql)
    
    
def BALNO():
    sql = """
        select ACNO=Balanceno,ACNAME=BalanceName from balancetype order by Balanceno
    """
    return DBComector.executeQuery('BOOL', sql)

def get_actp():
    sql = """
        select actpno,actpdesc from aactype order by actpno
    """
    return DBComector.executeQuery('BOOL', sql)

def PLNO():
    sql = """
        select ACNO=plno,ACNAME=plname from pltype order by plno
    """
    return DBComector.executeQuery('BOOL', sql)

def updcmd(sql):

    DBComector.executeSQL('KV', sql)

