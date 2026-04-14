from model import base
from DBConnect import DBComector

def UserList(comp):
    
    sql = f"""select userno,lname,employeeno,susedate=convert(varchar(10),susedate,121),eusedate=convert(varchar(10),eusedate,121),disabled,deptno,Email,offtel,movetel  from dbo.asyuser  a with (nolock)
    where compid='{comp}'
      order by userno """
    
    return DBComector.executeQuery('KV', sql)
    
def Useredit(userno):
    
    sql = f""" select top 1 userno,lname,employeeno,susedate=convert(varchar(10),susedate,121),eusedate=convert(varchar(10),eusedate,121),disabled,deptno,deptname='',Email,offtel,movetel from dbo.asyuser  a with (nolock)
      where userno='{userno}' """
    return DBComector.executeQuery('KV', sql)


def userdetail():
    sql = """ select userno,lname,employeeno,susedate=convert(varchar(10),susedate,121),eusedate=convert(varchar(10),eusedate,121),disabled,deptno,offtel,movetel from dbo.asyuser  a with (nolock)

      order by userno """
    return DBComector.executeQuery('KV', sql)
    
def updcmd(sql):
    sss=""
    add =list()
    DBComector.executeSQL('KV', sql)
