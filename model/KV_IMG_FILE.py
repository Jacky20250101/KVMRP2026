from model import base
from DBConnect import DBComector

class IMG_FILE():
    def __init__(self):
        self.IMG01 = str()
        self.IMG02 = str()
        self.IMG03 = str()
        self.IMG04 = str()
        self.IMG05 = str()
        self.IMG06 = str()
        self.IMG09 = str()
        self.IMG10 = 0
        self.IMG11 = 0
        self.IMG14 = str()
        self.IMG15 = str()
        self.IMG16 = str()
        self.IMG17 = str()
        self.IMG18 = str()
        self.IMA71 = str()
        self.IMG20 = '1'
        self.IMG21 = '1'
        self.IMG22 = 'S'
        self.IMG23 = 'Y'
        self.IMG24 = 'Y'
        self.IMG25 = 'N'
        self.IMG27 = 0
        self.IMG28 = 0
        self.IMG30 = 0
        self.IMG31 = 0
        self.IMG32 = 0
        self.IMG33 = 0
        self.IMG34 = 1
        self.IMG37 = str()
        self.IMGPLANT = str()
        self.IMGLEGAL = str()

        self.IMG10_U = 0

    def get(self):
        sql = """
            select IMG01,IMG10 FROM IMG_FILE 
            where 
            IMG01='{IMG01}' 
            AND IMG02 ='{IMG02}' 
            AND IMG03 = '{IMG03}' 
            AND IMG04 = '{IMG04}'
        """.format(**self.__dict__)
        return DBComector.executeQuery('tiptop-kv',sql)

    def creat(self):
        sql = """
            insert into Img_file 
            (IMG01,IMG02,IMG03,IMG04,IMG05,IMG06,IMG09,IMG10,IMG11,IMG14,IMG15,
            IMG16,IMG17,IMG18,IMG20,IMG21,IMG22,IMG23,IMG24,IMG25,IMG27,IMG28,
            IMG30,IMG31,IMG32,IMG33,IMG34,IMG37,IMGPLANT,IMGLEGAL) 
            Values 
            ('{IMG01}','{IMG02}','{IMG03}','{IMG04}','{IMG05}','{IMG06}','{IMG09}','{IMG10}','{IMG11}',
            to_date('{IMG14}' , 'yyyy-mm-dd hh24:mi:ss'),to_date('{IMG15}' , 'yyyy-mm-dd hh24:mi:ss'),
            to_date('{IMG16}' , 'yyyy-mm-dd hh24:mi:ss'),to_date('{IMG17}' , 'yyyy-mm-dd hh24:mi:ss'),
            to_date('{IMG18}' , 'yyyy-mm-dd hh24:mi:ss')+{IMA71},'{IMG20}','{IMG21}','{IMG22}','{IMG23}',
            '{IMG24}','{IMG25}','{IMG27}','{IMG28}','{IMG30}','{IMG31}','{IMG32}','{IMG33}','{IMG34}',
             to_date('{IMG37}' , 'yyyy-mm-dd hh24:mi:ss'),'{IMGPLANT}','{IMGLEGAL}')
        """.format(**self.__dict__)
        DBComector.executeSQL('tiptop-kv', sql)

    def creat2(self,add):
        sql = """
            insert into Img_file 
            (IMG01,IMG02,IMG03,IMG04,IMG05,IMG06,IMG09,IMG10,IMG11,IMG14,IMG15,
            IMG16,IMG17,IMG18,IMG20,IMG21,IMG22,IMG23,IMG24,IMG25,IMG27,IMG28,
            IMG30,IMG31,IMG32,IMG33,IMG34,IMG37,IMGPLANT,IMGLEGAL) 
            Values 
            (
            :IMG01,:IMG02,:IMG03,:IMG04,:IMG05,
            :IMG06,:IMG09,:IMG10,:IMG11,
            to_date(:IMG14 , 'yyyy-mm-dd hh24:mi:ss'),
            to_date(:IMG15 , 'yyyy-mm-dd hh24:mi:ss'),
            to_date(:IMG16 , 'yyyy-mm-dd hh24:mi:ss'),
            to_date(:IMG17 , 'yyyy-mm-dd hh24:mi:ss'),
            to_date(:IMG18 , 'yyyy-mm-dd hh24:mi:ss') + :IMA71,
            :IMG20,:IMG21,:IMG22,:IMG23,:IMG24,:IMG25,
            :IMG27,:IMG28,:IMG30,:IMG31,:IMG32,:IMG33,:IMG34,
            to_date(:IMG37 , 'yyyy-mm-dd hh24:mi:ss'),
            :IMGPLANT,:IMGLEGAL)
        """
        DBComector.executeSQL2('tiptop-kv', sql,add)

    def updata(self):
        sql = """
            select IMG10 FROM IMG_FILE 
            where 
            IMG01 = '{IMG01}' 
            AND IMG02 = '{IMG02}' 
            AND IMG03 = '{IMG03}' 
            AND IMG04 = '{IMG04}'
        """.format(**self.__dict__)
        img10 = DBComector.executeQuery('tiptop-kv',sql)
        self.IMG10_U = img10[0]['IMG10']
        sql = """
            update IMG_FILE 
            set IMG10 = {IMG10}+{IMG10_U} 
            where  
            IMG01 = '{IMG01}' 
            AND IMG02 = '{IMG02}' 
            AND IMG03 = '{IMG03}' 
            AND IMG04 = '{IMG04}'
        """.format(**self.__dict__)
        DBComector.executeSQL('tiptop-kv', sql)

    def sumIMG10(self):
        sql = """
            SELECT SUM(img10*img21) img10 
            FROM img_file 
            WHERE img01 = '{IMG01}' 
            AND img23 in ('Y','N') 
            AND img10 > 0 
        """.format(**self.__dict__)
        img10 = DBComector.executeQuery('tiptop-kv',sql)
        if img10:
            img10 = img10[0]
            img10 = img10 if img10['IMG10'] != None else {'IMG10' : 0}
        else:
            img10 = {'IMG10' : 0}

        return img10['IMG10']