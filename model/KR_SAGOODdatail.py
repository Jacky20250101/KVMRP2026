from model import base
from DBConnect import DBComector

class SAGOODdatail():
    def __init__(self):
        self.SAGOOD_no = None
        self.SAOUTlink = None
        self.AT_LINK = None
        self.PR_CLASS = None
        self.ACC_NO = None
        self.PR_NO = None
        self.PR_NAME = None
        self.ORDERpmany = None
        self.GOODboxmany = None
        self.GOODmany = None
        self.PR_CENT = None
        self.PR_PACKmany = None
        self.PR_PACKcent = None
        self.GOODprice = None
        self.GOOD_pricetk = None
        self.GOOD_mycent = None
        self.TAKEmoney = None
        self.GOODmoney = None
        self.GDELmoney = None
        self.GOODover = None
        self.PRINTprice = None
        self.SAOUT_NO = None
        self.PAYget = None
        self.DISCount = None
        self.GOODbox = None
        self.heirship = None

    def creat(self):
        add = [
            self.SAGOOD_no, self.SAOUTlink, self.AT_LINK, self.PR_CLASS, self.ACC_NO, self.PR_NO, self.PR_NAME, self.ORDERpmany, self.GOODboxmany, self.GOODmany,
            self.PR_CENT, self.PR_PACKmany, self.PR_PACKcent, self.GOODprice, self.GOOD_pricetk, self.GOOD_mycent, self.TAKEmoney, self.GOODmoney, self.GDELmoney,
            self.GOODover,self.PRINTprice, self.SAOUT_NO, self.PAYget, self.DISCount, self.GOODbox, self.heirship
        ]
        sql = """
            insert into SAGOODdetail
            (SAGOOD_no,SAOUTlink,AT_LINK,PR_CLASS,ACC_NO,PR_NO,PR_NAME,ORDERpmany,GOODboxmany,GOODmany,
            PR_CENT,PR_PACKmany,PR_PACKcent,GOODprice,GOOD_pricetk,GOOD_mycent,TAKEmoney,GOODmoney,GDELmoney,GOODover,
            PRINTprice,SAOUT_NO,PAYget,DISCount,GOODbox,heirship)
             values(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
        """
        DBComector.executeSQL('KV', sql, add)
        
    def Barchcreat(self,parameter):
        add = [
            self.SAGOOD_no, self.SAOUTlink, self.AT_LINK, self.PR_CLASS, self.ACC_NO, self.PR_NO, self.PR_NAME, self.ORDERpmany, self.GOODboxmany, self.GOODmany,
            self.PR_CENT, self.PR_PACKmany, self.PR_PACKcent, self.GOODprice, self.GOOD_pricetk, self.GOOD_mycent, self.TAKEmoney, self.GOODmoney, self.GDELmoney,
            self.GOODover,self.PRINTprice, self.SAOUT_NO, self.PAYget, self.DISCount, self.GOODbox, self.heirship
        ]
        sql = """
            insert into SAGOODdetail
            (SAGOOD_no,SAOUTlink,AT_LINK,PR_CLASS,ACC_NO,PR_NO,PR_NAME,ORDERpmany,GOODboxmany,GOODmany,
            PR_CENT,PR_PACKmany,PR_PACKcent,GOODprice,GOOD_pricetk,GOOD_mycent,TAKEmoney,GOODmoney,GDELmoney,GOODover,
            PRINTprice,SAOUT_NO,PAYget,DISCount,GOODbox,heirship)
             values(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
        """
        DBComector.executeSQL2('KV', sql,parameter)