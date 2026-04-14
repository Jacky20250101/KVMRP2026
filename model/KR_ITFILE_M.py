from model import base
from DBConnect import DBComector


class ITFILE_M():
    def __init__(self):
        self.FACTORY_NO = str()
        self.USERNO = str()
        self.UP_DATE = str()
        self.ITF01 = str()

    def creat(self):
        sql="""
            INSERT INTO ITFILE_M (FACTORY_NO,USERNO,UP_DATE,ITF01) VALUES ('{FACTORY_NO}', '{USERNO}', '{UP_DATE}','{ITF01}')
        """.format(**self.__dict__)
        #logging.info(sql)
        DBComector.executeSQL('KV', sql)

    def get(self):
        sql="""
            select ISEQ from ITFILE_M
            where
            FACTORY_NO = '{FACTORY_NO}'
            and USERNO = '{USERNO}'
            and UP_DATE = '{UP_DATE}'
        """.format(**self.__dict__)
        return DBComector.executeQuery('KV', sql)