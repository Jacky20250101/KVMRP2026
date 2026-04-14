from model import base
from DBConnect import DBComector

class WorkSheetProduct():
    def __init__(self):
        self.WSName = str()
        self.PN = str()
        self.PackageCode = str()

    def get(self):
        sql = """
            select 
            ROW_NUMBER() OVER(ORDER BY P.PN,P.PackageCode) AS id,
            P.* 
            from WorkSheetProduct WSP
            LEFT JOIN Product P on P.PN = WSP.PN and P.PackageCode = WSP.PackageCode
            LEFT JOIN IMA_FILE on IMA01 = P.PN
            where
            WSName = '{WSName}'
            and IMAACTI = 'Y'
            ORDER BY P.PN,P.PackageCode
        """.format(**self.__dict__)
        return DBComector.executeQuery('WS', sql)

    def get_PN(self):
        sql = """
            select 
            ROW_NUMBER() OVER(ORDER BY WSP.PN,WSP.PackageCode) AS id,
            WS.* 
            from WorkSheetProduct WSP
            LEFT JOIN IMA_FILE on IMA01 = WSP.PN
            LEFT JOIN WorkSheet WS on WS.Name = WSP.WSName
            where
            WSP.PN = '{PN}'
            and WSP.PackageCode = '{PackageCode}'
            and IMAACTI = 'Y'
            ORDER BY WSP.PN,WSP.PackageCode
        """.format(**self.__dict__)
        return DBComector.executeQuery('WS', sql)
