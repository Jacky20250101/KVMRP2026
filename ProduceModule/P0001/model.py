from model import base
from DBConnect import DBComector

def Selldata(en,tade):
    sql = f"""
        SELECT  Ogb04,ogb092,ogbud02,sum(ogbud08) ogbud08,sum(Ogb912) Ogb912 FROM (
        SELECT  Ogb04,ogb092,ogbud02,ogbud08,Ogb912 FROM KV.Ogb_file 
        LEFT JOIN KV.oga_file ON oga01=ogb01
        WHERE 
        oga41= '{en}' 
        AND oga69 =TO_date('{tade}','yyyy-mm-dd') 
        and substr(Ogb04,1,1) <> 'M'
        AND ogaconf <>'X' 
        AND ogb17 ='N' 
        and ogbud08 is not null
        UNION ALL 
        SELECT  Ogb04,ogg092,ta_ogg05,ta_ogg01,Ogb912 FROM KV.Ogb_file 
        LEFT JOIN KV.oga_file ON oga01=ogb01
        LEFT JOIN kv.ogg_file ON ogg01=ogb01 AND ogg03=ogb03 AND ogg20='1' AND ta_ogg01>0 
        WHERE 
        oga41= '{en}' 
        AND oga69 =TO_date('{tade}','yyyy-mm-dd') 
        AND ogaconf <>'X' 
        AND ogg20='1' 
        AND ta_ogg01>0 
        UNION ALL 
        SELECT imn03,imn06,imnud05,imnud10 , imn32 FROM kv.imn_file 
        LEFT JOIN kv.imm_file ON imn01=imm01
        WHERE 
        ta_imm001='{en}'
        AND immud13 =TO_date('{tade}','yyyy-mm-dd') 
        AND SUBSTR(imm01,2,4) in ('M040','M041','M045') 
        AND immconf <>'X' 
        and substr(imn03,1,1) <> 'M'
        ) oga1
        GROUP BY Ogb04,ogb092,ogbud02
        ORDER BY Ogb04,ogb092
    """
    return DBComector.executeQuery2('tiptop-kv', sql)

def XMC_FILE(date):
    sql  = f"""
    select * from XMC_FILE
    where
    to_char(xmc03,'yyyy-mm-dd') = '{date}'
    and TA_XMC001 = 'A1'
    """
    return DBComector.executeQuery2('tiptop-kv', sql)

def orderdata(product,date,prsize):
    sql = f"""
    select OEB01,OEA03,OCC02,to_char(oeb15,'yyyy-mm-dd') OEB15,OEBUD10,OEB917,OEB13 from OEB_FILE
    LEFT JOIN OEA_FILE ON OEB01 = OEA01
    LEFT JOIN OCC_FILE ON OEA03 = OCC01
    --left join ogb_file on oeb01=ogb31 and  oeb03=ogb32
    --LEFT JOIN ogg_file ON ogg01=ogb01 AND ogg03=ogb03
    where oeaconf<>'X'
    and TO_CHAR(OEA02,'yyyy-mm-dd') = '{date}'
    and OEB04 = '{product}'

    """

    return DBComector.executeQuery('tiptop-kv', sql)
    
def orderdata1(product,date,prsize):
    sql = f"""
    select DISTINCT  OEB01,OEA03,OCC02,to_char(oeb15,'yyyy-mm-dd') OEB15,OEBUD10,OEB917,OEB13
    ,CASE 
        WHEN nvl(ogb17,'') = 'N' THEN nvl(ogbud02,'')
        ELSE nvl(ta_ogg05,'')
        END as OGBUD02 from OEB_FILE
    LEFT JOIN OEA_FILE ON OEB01 = OEA01
    LEFT JOIN OCC_FILE ON OEA03 = OCC01
    left join ogb_file on oeb01=ogb31 and  oeb03=ogb32
    LEFT JOIN ogg_file ON ogg01=ogb01 AND ogg03=ogb03
    where oeaconf<>'X'
    and oea02 =TO_date('{date}','yyyy-mm-dd')
    and OEB04 = '{product}'
    
    """
    
    return DBComector.executeQuery('tiptop-kv', sql)

def orderdata2(date):
    sql = f"""
    select OEB01,OEB04,OEA03,OCC02,to_char(oeb15,'yyyy-mm-dd') OEB15,sum(OEBUD10) OEBUD10,sum(OEB917) OEB917,sum(OEB13) OEB13 from OEB_FILE
    LEFT JOIN OEA_FILE ON OEB01 = OEA01
    LEFT JOIN OCC_FILE ON OEA03 = OCC01
    where
    TO_CHAR(OEA02,'yyyy-mm-dd') = '{date}'
    GROUP BY OEB01,OEA03,OCC02,to_char(oeb15,'yyyy-mm-dd'),OEB04
	ORDER BY OEB04,OEB15
    """
    return DBComector.executeQuery2('tiptop-kv', sql)