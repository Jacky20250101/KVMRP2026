from model import base
from DBConnect import DBComector

class Product():
    def __init__(self):
        self.PN = str()
        self.PackageCode = str()

    def get(self):
        sql = """
            select 
            ROW_NUMBER() OVER(ORDER BY PN,PackageCode) AS id,
            Product.* from Product
            LEFT JOIN IMA_FILE on IMA01 = PN
            where
            IMAACTI = 'Y'
            ORDER BY PN,PackageCode
        """
        return DBComector.executeQuery('WS', sql)
    def getWT(self):
        sql = """
            select  
            ROW_NUMBER() OVER(ORDER BY ima01,tc_imc02) AS id,
            ima01 as PN,ima02 Name,tc_imc02 PackageCode,tc_imc06 LowerLimit,tc_imc07 UpperLimit,case when tc_imc04='y' then tc_imc05 else 0 end  FixedWeight  from wt.dbo.TC_IMC_FILE with (nolock)
            LEFT JOIN wt.dbo.IMA_FILE with (nolock) on IMA01 = tc_imc01
            where
            IMAACTI = 'Y'
            ORDER BY ima01,tc_imc02

        """
        return DBComector.executeQuery('WS', sql)

    def get_s(self):
        sql = """
            select 
            ROW_NUMBER() OVER(ORDER BY PN,PackageCode) AS id,
            Product.* from Product
            LEFT JOIN IMA_FILE on IMA01 = PN
            where
            IMAACTI = 'Y'
            and PN = '{PN}'
            and PackageCode = '{PackageCode}'
            ORDER BY PN,PackageCode
        """.format(**self.__dict__)
        return DBComector.executeQuery('WS', sql)