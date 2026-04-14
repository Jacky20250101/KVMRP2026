from model import base
from DBConnect import DBComector
import time

class TaskLog():
    def __init__(self):
        self.TL01 = str()
        self.TL02 = str()
        self.TL03 = str()
        self.TL04 = str()

    def getMaxTL02(self):
        sql = """
            select max(TL02) TL02 from TaskLog
            where
            TL01 = '{TL01}'
            and TL02 LIKE '{TL02}%'
        """.format(**self.__dict__)
        return DBComector.executeQuery('KV', sql)

    def creatLog(self):
        YY = time.strftime("%Y", time.localtime())[2:]
        MM = time.strftime("%m", time.localtime())
        form = self.TL01+'-'+YY+MM
        self.TL02 = form
        maxTL02 = self.getMaxTL02()[0]['TL02']
        nextcode = int(maxTL02.split("-")[1][4:] if maxTL02 != None else '0')
        nextcode = "%04d" % (nextcode + 1)
        wtcode = form + nextcode
        self.TL02 = wtcode
        self.TL03 = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
        sql = """
            insert into TaskLog (TL01,TL02,TL03,TL04) 
            values ('{TL01}','{TL02}','{TL03}','{TL04}')
        """.format(**self.__dict__)
        DBComector.executeSQL('KV', sql)

if __name__ == '__main__':
    #print(time.strftime("%m", time.localtime()))
    log = TaskLog()
    log.TL01 = 'KV0001'
    log.TL04 = 'w2920531'
    log.creatLog()
    print(log.__dict__)