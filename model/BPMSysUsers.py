from model import base
from DBConnect import DBComector

class BPMSysUsers():
    def __init__(self):
        self.Account = str()
        self.TT_prno = str()

    def get(self):
        sql = """
            select Account,HRother_dept,TT_prno,other_Smno from BPMSysUsers 
            where 
            Account = '{Account}'
        """.format(**self.__dict__)
        return DBComector.executeQuery('BPM', sql)

    def getOperation(self):
        sql = """
                    select Account,HRother_dept,TT_prno,other_Smno from BPMSysUsers 
                    where 
                    Account = '{Account}'
                """.format(**self.__dict__)
        ls = DBComector.executeQuery('BPM', sql)
        operation = ls[0]['other_Smno'].split(',')
        return operation
        
    def GetBehno(self):
        sql = """
                    select [id],Cname,Beh_no from Users 
                    where 
                    [id] = '{Account}'
                """.format(**self.__dict__)
        ls = DBComector.executeQuery('KV', sql)
        operation = ls[0]['Beh_no'].split(',')
        return operation


if __name__ == '__main__':
    bpmuser = BPMSysUsers()
    bpmuser.Account = 'w2920531'
    print(bpmuser.getOperation())