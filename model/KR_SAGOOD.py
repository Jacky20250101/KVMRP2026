from model import base
from DBConnect import DBComector

class SAGOOD():
    def __init__(self):
        self.SAGOOD_no = None
        self.SAGOODdate = None
        self.SAOUT_NO = None
        self.FA_no = None
        self.FA_sname = None
        self.FA_TEL1 = None
        self.FA_ADD2 = None
        self.SALES_name = None
        self.GOODsentpo = None
        self.CAR_NO = None
        self.ORDER_NO = None
        self.DELmoney = None
        self.GOODtmoney = None
        self.TAKEtmoney = None
        self.DTOTmoney = None
        self.DEPORT = None
        self.TAKE_NO = None
        self.TAKEdel = None
        self.GOODTAXno = None
        self.ACCsub_no = None
        self.GOODprint = None
        self.TAKEprint = None
        self.CHINGtake = None
        self.FA_snameBox = None
        self.GOODboxT = None
        self.SENDclub = None
        self.ADDalias = None
        self.GETproduct = None
        self.PAYgetT = None
        self.DISCountT = None
        self.SENDdate = None
        self.GOODprint1 = None
        self.PRINTtime = None
        self.GOODcash = None
        self.SM_no = None
        self.RECPAYno = None
        self.pick_no = None
        self.ttform_no = None
        self.SENDcluber = None
        self.SENDcluber2 = None
        self.SENDcluber3 = None
        self.arrival1 = None
        self.arrival2 = None

    def creat(self):
        add = [self.SAGOOD_no,self.SAGOODdate,self.SAOUT_NO,self.FA_no,self.FA_sname,self.FA_TEL1,self.FA_ADD2,self.SALES_name,self.GOODsentpo,self.CAR_NO,
               self.ORDER_NO,self.DELmoney,self.GOODtmoney,self.TAKEtmoney,self.DTOTmoney,self.DEPORT,self.TAKE_NO,self.TAKEdel,self.GOODTAXno,self.ACCsub_no,
               self.GOODprint,self.TAKEprint,self.CHINGtake,self.FA_snameBox,self.GOODboxT,self.SENDclub,self.ADDalias,self.GETproduct,self.PAYgetT,self.DISCountT,
               self.SENDdate,self.GOODprint1,self.PRINTtime,self.GOODcash,self.SM_no,self.RECPAYno,self.pick_no,self.ttform_no,self.SENDcluber,self.SENDcluber2,
               self.SENDcluber3,self.arrival1,self.arrival2]
        sql = """
            insert into SAGOOD 
            (SAGOOD_no,SAGOODdate,SAOUT_NO,FA_no,FA_sname,FA_TEL1,FA_ADD2,SALES_name,GOODsentpo,CAR_NO,ORDER_NO,DELmoney,GOODtmoney,TAKEtmoney,DTOTmoney,DEPORT,TAKE_NO,TAKEdel,
            GOODTAXno,ACCsub_no,GOODprint,TAKEprint,CHINGtake,FA_snameBox,GOODboxT,SENDclub,ADDalias,GETproduct,PAYgetT,DISCountT,SENDdate,GOODprint1,PRINTtime,GOODcash,SM_no,RECPAYno,
            pick_no,ttform_no,SENDcluber,SENDcluber2,SENDcluber3,arrival1,arrival2)
            values(
            ?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,
            ?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,
            ?,?,?,?,?,?,?)
        """
        DBComector.executeSQL('KV', sql,add)