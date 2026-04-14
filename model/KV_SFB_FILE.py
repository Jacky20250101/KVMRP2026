from model import base
from DBConnect import DBComector


class SFB_FILE():
    def __init__(self):
        self.data = list()
        self.SFB01 = str()
        self.SFB04 = str()
        self.SFB09 = str()
        self.SFB81 = str()
        self.SFB82 = str()
        self.SFBPLANT = str()

    def get(self):
        sql = """
            select SFB01,SFB05,SFB81,SFB82,SFBPLANT,SFB13,SFBUD04 from SFB_FILE
            where 1 = 1 
        """
        sql += "AND SFB01 = '" + self.SFB01 + "' "
        return DBComector.executeQuery('tiptop-kv',sql)

    def get2(self):
        sql = """
            select SFB01,SFB05,IMA02,GEM02 from SFB_FILE 
            left join IMA_FILE on IMA01 = SFB05 
            left join GEM_FILE on GEM01 = SFB82 
            where 1 = 1 and sfb87='Y' 
        """
        sql += "AND TO_CHAR(SFB_FILE.SFB81, 'yyyy-mm-dd') > (select TO_CHAR(SMA53, 'yyyy-mm-dd') from SMA_FILE) "
        sql += "AND TO_CHAR(SFB_FILE.SFB13, 'yyyy-mm-dd') = '" + self.SFB81 + "' " if self.SFB81 else ""
        sql += "AND SFB82 like'" + self.SFB82 + "%' " if self.SFB82 else ""
        sql += "and SFBPLANT = '" + self.SFBPLANT + "' " if self.SFBPLANT else ""
        return DBComector.executeQuery('tiptop-kv', sql)
    def updataSFB09(self):
        sql = """
            update SFB_FILE set SFB09 = {SFB09},SFB04 = '{SFB04}' where SFB01 = '{SFB01}'
        """.format(**self.__dict__)
        DBComector.executeSQL('tiptop-kv', sql)

if __name__ == '__main__':
    sfb = SFB_FILE()
    #sfb.SFB01 = 'YS013-20030005'
    print(sfb.get())