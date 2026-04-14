import time, datetime
import logging
from model import base
from DBConnect import DBComector

programName = 'S0014'
log_filename = 'S0014-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\Test\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')

def shippingData(SM_no,date):
    sql = f"""
        select SAGOOD.*,
        case 
        when GOODprint = 'N' then '新單'
        when GOODprint = 'Y' then '印表'
        when GOODprint = 'T' then '轉出'
        end statusA 
        from SAGOOD
        where
        SAGOODdate = '{date}'
        and SM_no = '{SM_no}'
        order by SAGOODdate,SAGOOD_no
    """
    return DBComector.executeQuery('KV', sql)

def shipline():
    sql = f"""
        select OBZ01, OBZ04 || '-'|| OBZ02 as OBZ02,OBZ04 from kv.OBZ_file 
        where OBZACTI='Y'
        order by OBZ01
    """
    return DBComector.executeQuery('tiptop-kv', sql)


def ShipData(date,sline,GEN02):
    addsql =f""" and TA_OGA009 ='{sline}' """
    if sline =="":
        addsql=""
        
    if GEN02 !="":
        addsql = addsql + f""" and G.GEN02 like '%{GEN02}%' """
    sql = f"""
    select G.GEN02,h.GEN02 as OGAUD04DESC,OGB01,OGA032,OGB04,OGB06
    ,case when ogb17 ='N' then ogbud02 else TA_OGG05 end ogbud02,to_char(oga02,'mm-dd') oga02
    ,to_char(oga69,'mm-dd') oga69
    ,case when ogb17 ='N' then OGBUD08 else ta_ogg01 end as OGBUD08
    ,case when ogb17 ='N' then case when ogb05='KG' then ogb912 else ogbud07 end else case when ogg15='KG' then OGG12 else ta_ogg12 end end as OGB912
    ,case when ogb17 ='N' then ogb092 else ogg092 end ogb092 
    ,case when ogb17 ='N' then OGB910 else OGG10 end OGB910,TA_OCC014||TA_occ012 as TAOCC014
    ,nvl(TA_OGA010,'') as TA_OGA021,OGA47,case when oga32='C10010' then '收現;' else '' end || nvl(OAO06,'') || nvl(TA_OCC024,'') as TAOCC024,OGA41
    from  kv.ogb_file b 
    inner join kv.oga_file a on a.oga01=ogb01 
    LEFT JOIN KV.OCC_FILE on OCC01 = OGA04  
    LEFT JOIN kv.ogg_file ON ogg01=ogb01 AND ogg03=ogb03 AND ogg20='1'
    LEFT JOIN KV.GEN_FILE G on G.GEN01 = OGAUD03	
    LEFT JOIN KV.GEN_FILE H on H.GEN01 = OGAUD04
    LEFT JOIN (SELECT OAO01, LISTAGG(OAO06, ';') WITHIN GROUP (ORDER BY OAO04 ) AS OAO06
            FROM kv.OAO_FILE 
            inner join kv.oga_file on oga01=oao01
            WHERE OGA02 =TO_date('{date}','yyyy-mm-dd')  
            GROUP BY OAO01) C on oao01 = oga01
    where ogb04 not like  'M%'   
    and SUBSTR(ogb04,1, 1) <> 'M'
    and ogb04 not like 'BCC%'	    
    and (ogb17 = 'N' or (ogb17 = 'Y' AND ta_ogg01>0)) 
    and (ogaconf <>'X' or (ogaconf ='X' and OGA01 LIKE '__503%')) 
    and OGA02 =TO_date('{date}','yyyy-mm-dd') 
    {addsql}
    order by OGAUD03,TA_OCC014,TA_occ012,OGB01
    """
    logging.info(sql)
    imm01= """         union all 
            select '2' picktype,imnud05,imm01,to_char(imm02,'mm-dd') oga02,to_char(immud13,'mm-dd') oga69,imnud06 ogb01,imn10
            ,case when c1.occ02 is null then c2.occ02 else c1.occ02 end OCC02 ,imn03,ima02 || '  ' || imn16 as ima02,TA_IMM002,IMM03,imn06,IMN30
            ,'' as sfe01,0 as sfeqty,IMN02
            from  kv.imn_file b 
            inner join kv.imm_file a on a.imm01=imn01 
            left join kv.oga_file on oga01=imnud06 
            LEFT JOIN KV.OCC_FILE C1 on C1.OCC01 = OGA04 
            LEFT JOIN KV.OCC_FILE C2 on C2.OCC01 = TA_IMM002  
            LEFT JOIN KV.ima_FILE on imn03 = ima01  
            where (imn03 like '%H' or imn03 in ('2DL4001P','2DL4101P'))  
            and ta_imm001 = '{oga41}' 
             and SUBSTR(imn03, 1, 1) <> 'M' 
            and TA_IMM002 not in ('PN0225','PN0146','F20465','PN0145','PN0154') 
                    and immud13 >= TO_date('{date}','yyyy-mm-dd') 
                    and immconf <>'X' 
                    and SUBSTR(imm01,2,4) in ('M040','M041','M045') """
    return DBComector.executeQuery('tiptop-kv', sql)
    
def CountData(date,sline,GEN02):
    addsql =f""" and TA_OGA009 ='{sline}' """
    if sline =="":
        addsql=""
        
    if GEN02 !="":
        addsql = addsql + f""" and G.GEN02 like '%{GEN02}%' """
    sql = f"""
        select GEN02,OGAUD04DESC,ogbud02,OGB01,OGA032,sum(OGBUD08) as OGBUD08,sum(OGB912) as OGB912,OGB910,TAOCC014,TA_OGA021,OGA47,OGAUD03,TAOCC024 from (
        select G.GEN02,h.GEN02 as OGAUD04DESC,OGB01,OGA032
         ,case when ogb17 ='N' then ogbud02 else TA_OGG05 end ogbud02,to_char(oga02,'mm-dd') oga02
         ,to_char(oga69,'mm-dd') oga69
         ,case when ogb17 ='N' then OGBUD08 else ta_ogg01 end as OGBUD08
        ,case when ogb17 ='N' then case when ogb05='KG' then ogb912 else ogbud07 end else case when ogg15='KG' then OGG12 else ta_ogg12 end end as OGB912
        ,case when ogb17 ='N' then ogb092 else ogg092 end ogb092 
            ,case when ogb17 ='N' then OGB910 else OGG10 end OGB910,TA_OCC014||TA_occ012 as TAOCC014,nvl(TA_OGA010,'') as TA_OGA021,OGA47,OGAUD03
         ,case when oga32='C10010' then '收現;' else '' end || nvl(OAO06,'') || nvl(TA_OCC024,'') as TAOCC024   from  kv.ogb_file b 
        inner join kv.oga_file a on a.oga01=ogb01 
        LEFT JOIN KV.OCC_FILE on OCC01 = OGA04  
        LEFT JOIN kv.ogg_file ON ogg01=ogb01 AND ogg03=ogb03 AND ogg20='1'
         LEFT JOIN KV.GEN_FILE G on G.GEN01 = OGAUD03
         LEFT JOIN KV.GEN_FILE H on H.GEN01 = OGAUD04
         LEFT JOIN (SELECT OAO01, LISTAGG(OAO06, ';') WITHIN GROUP (ORDER BY OAO04 ) AS OAO06
            FROM kv.OAO_FILE 
            inner join kv.oga_file on oga01=oao01
            WHERE OGA02 =TO_date('{date}','yyyy-mm-dd')  
            GROUP BY OAO01) C on oao01 = oga01
        where ogb04 not like  'M%'   
        and SUBSTR(ogb04,1, 1) <> 'M' 
        and (ogb17 = 'N' or (ogb17 = 'Y' AND ta_ogg01>0)) 
        and (ogaconf <>'X' or (ogaconf ='X' and OGA01 LIKE '__503%')) 
        and OGA02 =TO_date('{date}','yyyy-mm-dd') 
        {addsql}
        ) T
        Group by GEN02,OGAUD04DESC,ogbud02,OGB01,OGA032,OGB910,TAOCC014,TA_OGA021,OGA47,OGAUD03,TAOCC024
        order by OGAUD03,OGB01
    """
    logging.info(sql)
    
    return DBComector.executeQuery('tiptop-kv', sql)

def up_TAOGA021(sqltemp,sqllist):
    DBComector.execMany('tiptop-kv', sqltemp ,sqllist)
    
