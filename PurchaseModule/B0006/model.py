from model import base
from DBConnect import DBComector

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