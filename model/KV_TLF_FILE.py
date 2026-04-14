from model import base
from DBConnect import DBComector

class TLF_FILE():
    def __init__(self):
        self.TLF01 = str()
        self.TLF02 = 60
        self.TLF020 = ' '
        self.TLF021 = ' '
        self.TLF022 = ' '
        self.TLF023 = ' '
        self.TLF024 = str()
        self.TLF025 = str()
        self.TLF026 = str()
        self.TLF027 = str()
        self.TLF03 = 50
        self.TLF030 = str()
        self.TLF031 = str()
        self.TLF032 = ' '
        self.TLF033 = str()
        self.TLF034 = str()
        self.TLF035 = str()
        self.TLF036 = str()
        self.TLF037 = str()
        self.TLF04 = ' '
        self.TLF05 = ' '
        self.TLF06 = str()
        self.TLF09 = str()
        self.TLF10 = str()
        self.TLF11 = str()
        self.TLF12 = 1
        self.TLF13 = 'asft6201'
        self.TLF17 = ' '
        self.TLF18 = str()
        self.TLF19 = str()
        self.TLF60 = 1
        self.TLF61 = 'YS080'
        self.TLF62 = str()
        self.TLF902 = str()
        self.TLF903 = ' '
        self.TLF904 = str()
        self.TLF905 = str()
        self.TLF906 = str()
        self.TLF907 = 1
        self.TLFCOST = ' '
        self.TLFPLANT = str()
        self.TLFLEGAL = 'KV'
        self.TLF012 = ' '
        self.TLF013 = 0

    def creat(self):
        sql = """
            insert into tlf_file (
            TLF01,TLF02,TLF020,TLF021,TLF022,TLF023,TLF024,TLF025,TLF026,TLF027,TLF03,TLF030,TLF031,
            TLF032,TLF033,TLF034,TLF035,TLF036,TLF037,TLF04,TLF05,TLF06,TLF07,TLF08,TLF09,TLF10,TLF11,TLF12,TLF13,TLF17,TLF18,
            TLF19,TLF60,TLF61,TLF62,TLF902,TLF903,TLF904,TLF905,TLF906,TLF907,TLFCOST,TLFPLANT,TLFLEGAL,TLF012,TLF013) 
            Values (
            '{TLF01}',{TLF02},'{TLF020}','{TLF021}','{TLF022}','{TLF023}',{TLF024},'{TLF025}','{TLF026}',{TLF027},{TLF03},'{TLF030}','{TLF031}',
            '{TLF032}','{TLF033}',{TLF034},'{TLF035}','{TLF036}',{TLF037},'{TLF04}','{TLF05}',to_date('{TLF06}', 'yyyy-mm-dd hh24:mi:ss'),
            to_date(to_char(sysdate,'yyyy-mm-dd'),'yyyy-mm-dd hh24:mi:ss'),to_char(sysdate,'hh24:mi:ss'),'{TLF09}',{TLF10},'{TLF11}',{TLF12},
            '{TLF13}','{TLF17}',{TLF18},'{TLF19}',{TLF60},'{TLF61}','{TLF62}','{TLF902}','{TLF903}','{TLF904}','{TLF905}',{TLF906},{TLF907},
            '{TLFCOST}','{TLFPLANT}','{TLFLEGAL}','{TLF012}',{TLF013})
        """.format(**self.__dict__)
        DBComector.executeSQL('tiptop-kv', sql)