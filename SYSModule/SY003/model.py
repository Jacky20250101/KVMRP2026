from model import base
from DBConnect import DBComector


def UserList():
    sql = """ select userno,lname,employeeno,susedate=convert(varchar(10),susedate,121),eusedate=convert(varchar(10),eusedate,121),disabled,deptno,Email,offtel,movetel  from dbo.asyuser  a with (nolock)

      order by userno """

    return DBComector.executeQuery('KV', sql)
    

def asyuserrgt(userno):
    sql = f"""
            select a.moduno,modudesc,a.funcno,funcdesc,addrgt,viewrgt,modrgt,delrgt from dbo.asyuserrgt a
    left join dbo.asymod1 b on a.moduno=b.moduno
    left join dbo.asymod3 c on a.funcno=c.funcno
    where userno='{userno}' 
    """
    return DBComector.executeQuery('KV', sql)
def PickDetail(tbid,seqno):
    
    seqnum = '{' + str(seqno) +'}'
    sql = f"""
        select a.SORTNO,a.ACNO,ACNAME,OSEQNO,STATUS='' from aacprofiti a
        left join aacno b on a.acno=b.acno
        where  tbid='{tbid}'
        and oseqno='{seqnum}'
        order by a.sortno
    """

    return DBComector.executeQuery('KV-198', sql)
    
def up_SQL(sqltemp,sqllist):
    DBComector.executeList('KV-198', sqltemp ,sqllist)
    