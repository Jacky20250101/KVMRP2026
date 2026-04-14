from model import base
from DBConnect import DBComector

def produceCode(date):
    
    sql = f"""
        select FACDATE,WHNO,SLAUNO=case when SLAUNO='' then INFACTNO else SLAUNO end,TRUCKNO,STR_PRDTIME,END_PRDTIME,FARMWET,FARMQTY,PRDQTY,PRDWET,AVGWET,DEADQTY,DEADWET,SCALENO,CUSNO,CUSNA1,PRE_AVGWET,QC_D1QTY,QC_D1WET,WORKORDER
        from wt.dbo.chickenproduct
        where facdate='{date}'
        order by case when SLAUNO='' then INFACTNO else SLAUNO end
        """
  
    return DBComector.executeQuery('KVFS', sql)
    
  