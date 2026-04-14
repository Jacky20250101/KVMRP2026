from model import base
from DBConnect import DBComector

def ACCNOList():
    
    sql = """ select projectno,projectname,projecttext,remark from aacproject  order by projectno """
    
    return DBComector.executeQuery('KV', sql)
    
def getPJ(pno):
    sql = """ select top 1 projectno,projectname,projecttext,remark from aacproject  order by projectno """
    
    return DBComector.executeQuery('KV', sql)
    
def get_actp():
    sql = """
        select actpno,actpdesc from dbo.aactype with (nolock)
        order by actpno
    """
    return DBComector.executeQuery('KV', sql)

def up_PJ(sql):

    DBComector.executeSQL('KV', sql)