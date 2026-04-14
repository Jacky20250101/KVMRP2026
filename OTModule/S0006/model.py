from model import base
from DBConnect import DBComector

def shippingData(SM_no,date):
    sql = f"""
        select SAGOOD.*,
        case 
        when GOODprint = 'N' then '新單'
        when GOODprint = 'Y' then '印表'
        when GOODprint = 'T' then '轉出'
        end statusA 
        from SAGOOD
        where
        SAGOODdate = '{date}'
        and SM_no = '{SM_no}'
        order by SAGOODdate,SAGOOD_no
    """
    return DBComector.executeQuery('KV', sql)

def shippingUp(data):
    sql = f"""
        update SAGOOD set GOODprint ='Y' ,PRINTtime=getdate()
        where
        SAGOOD_no in ({data})
        and GOODprint='N'
    """
    DBComector.executeSQL('KV', sql)