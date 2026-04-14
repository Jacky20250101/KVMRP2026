from model import base
from DBConnect import DBComector

# Create your models here.

def USER_Login(user,password,comp):
    sql = f"""
        select compname,userno,password,fname,lname from asyuser a with (nolock)
        left join asycompany b on a.compid=b.compid
        where userno = '{user}'
        and a.compid='{comp}'
    """
    return DBComector.executeQuery('KV', sql)
    
def get_user_permissions(userno):
    # 查詢資料庫，根據用戶編號獲取權限
    sql = f"""
        select a.userno,a.moduno,c.modudesc,a.funcno,b.funcdesc,c.sortno  from  dbo.asyuserrgt a with(nolock)
    left join dbo.asymod3 b with(nolock) on a.moduno=b.moduno and a.funcno=b.funcno
    left join dbo.asymod1 c with(nolock) on a.moduno=c.moduno 
    where userno ='{userno}' 
    order by c.sortno ,b.sortno 
    """
    # 假設 DBComector.executeQuery 返回查詢結果的列表
    return DBComector.executeQuery('KV', sql)