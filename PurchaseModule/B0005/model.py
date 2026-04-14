from model import base
from DBConnect import DBComector

def data():
    sql = "SELECT * FROM WF_PO_debit"
    return DBComector.executeQuery('BPM-KFI', sql)

def upData(id,debit_desc,debit_datumnum,status,updateuser):
    sql = f"""
    UPDATE WF_PO_debit SET 
    debit_desc = '{debit_desc}',
    debit_datumnum = '{debit_datumnum}',
    status = '{status}', 
    updateuser = '{updateuser}', 
    updatetime = GETDATE() 
    WHERE id = '{id}'
    """
    DBComector.executeSQL('BPM-KFI', sql)