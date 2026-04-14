from model import base
from model import KR_ITFILE_D
from DBConnect import DBComector

class ITFILE_D_DAO(KR_ITFILE_D.ITFILE_D):
    def __init__(self):
        super().__init__()

    def checkStatus(self):
        sql = f"""
            select DISTINCT ITF04 from {self.tableName}
            where
            ITF04 = '{self.ITF04}'
            and STATUS = 'E'
            and IS_DEL = '0'
            and substring(ITF02,1,1) <> 'X'
        """
        return DBComector.executeQuery2('KV', sql)

    def creatDAO(self,parameter):
        sql = """
            INSERT INTO ITFILE_D
            (ISEQ,DSEQ,FUNC,DOCNO,BARCODE,NDATE,STATUS,IS_LOCK,IS_DEL,CR_DATE,CR_USERNO,UP_DATE,UP_USERNO,SPEC,DOC_TYPE,ITF01,ITF02,ITF03,ITF04) 
            VALUES 
            (?, ?, ?, ?, ?, ?, 'N','0','0', GETDATE(), ?, GETDATE(), 'Admin', ?, ?,?,?,?,?)
        """
        print(DBComector.executeSQL2('KV', sql,parameter))
        
    def creatDAOBackup(self,parameter):
        sql = """
            INSERT INTO KV_Backup.dbo.ITFILE_D
            (ISEQ,DSEQ,FUNC,DOCNO,BARCODE,NDATE,STATUS,IS_LOCK,IS_DEL,CR_DATE,CR_USERNO,UP_DATE,UP_USERNO,SPEC,DOC_TYPE,ITF01,ITF02,ITF03,ITF04) 
            VALUES 
            (?, ?, ?, ?, ?, ?, 'N','0','0', GETDATE(), ?, GETDATE(), 'Admin', ?, ?,?,?,?,?)
        """
        print(DBComector.executeSQL2('KV', sql,parameter))