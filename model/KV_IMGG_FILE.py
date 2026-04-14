from model import base
from DBConnect import DBComector

class IMGG_FILE():
    def __init__(self):
        self.IMGG00 = str()
        self.IMGG01 = str()
        self.IMGG02 = str()
        self.IMGG03 = str()
        self.IMGG04 = str()
        self.IMGG05 = str()
        self.IMGG06 = str()
        self.IMGG09 = str()
        self.IMGG10 = str()
        self.IMGG15 = str()
        self.IMGG16 = str()
        self.IMGG17 = str()
        self.IMGG18 = str()
        self.IMGG20 = str()
        self.IMGG21 = str()
        self.IMGG211 = str()
        self.IMGGPLANT = str()
        self.IMGGLEGAL = str()
        #外部
        self.IMA71 = str()


    def get(self):
        sql = """
            select * FROM IMGG_FILE 
            where 
            IMGG01='{IMGG01}' 
            AND IMGG02 = '{IMGG02}' 
            AND IMGG03 = '{IMGG03}' 
            AND IMGG04 = '{IMGG04}' 
            AND IMGG09 = '{IMGG09}' 
        """.format(**self.__dict__)
        return DBComector.executeQuery('tiptop-kv',sql)

    def creat(self):
        sql = """
        insert into Imgg_file 
        (IMGG00,IMGG01,IMGG02,IMGG03,IMGG04,IMGG05,IMGG06,IMGG09,IMGG10,
        IMGG15,IMGG16,IMGG17,IMGG18,IMGG20,IMGG21,IMGG211,IMGGPLANT,IMGGLEGAL) 
        Values 
        ('{IMGG00}','{IMGG01}','{IMGG02}','{IMGG03}','{IMGG04}','{IMGG05}','{IMGG06}','{IMGG09}','{IMGG10}',
        to_date('{IMGG15}' , 'yyyy-mm-dd hh24:mi:ss'),
        to_date('{IMGG16}' , 'yyyy-mm-dd hh24:mi:ss'),
        to_date('{IMGG17}' , 'yyyy-mm-dd hh24:mi:ss'),
        to_date('{IMGG18}' , 'yyyy-mm-dd hh24:mi:ss')+{IMA71},
        '{IMGG20}','{IMGG21}','{IMGG211}','{IMGGPLANT}','{IMGGLEGAL}')
        """.format(**self.__dict__)
        DBComector.executeSQL('tiptop-kv', sql)

    def creat2(self,add):
        sql = """
        insert into Imgg_file 
        (IMGG00,IMGG01,IMGG02,IMGG03,IMGG04,IMGG05,IMGG06,IMGG09,IMGG10,
        IMGG15,IMGG16,IMGG17,IMGG18,IMGG20,IMGG21,IMGG211,IMGGPLANT,IMGGLEGAL) 
        Values 
        (:IMGG00,:IMGG01,:IMGG02,:IMGG03,:IMGG04,:IMGG05,:IMGG06,:IMGG09,:IMGG10,
        to_date(:IMGG15 , 'yyyy-mm-dd hh24:mi:ss'),
        to_date(:IMGG16 , 'yyyy-mm-dd hh24:mi:ss'),
        to_date(:IMGG17 , 'yyyy-mm-dd hh24:mi:ss'),
        to_date(:IMGG18 , 'yyyy-mm-dd hh24:mi:ss')+:IMA71,
        :IMGG20,:IMGG21,:IMGG211,:IMGGPLANT,:IMGGLEGAL)
        """
        DBComector.executeSQL2('tiptop-kv', sql,add)