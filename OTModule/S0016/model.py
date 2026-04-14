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

def PriceData(date,oeb04):
    addsql=""
    if oeb04 !="":
        addsql =" and oeb04 like '%"+ oeb04 +"%'"
    sql = f"""
       select oea01,to_char(oea02,'yyyy-mm-dd') as OEA02 ,oea04,occ02,oea14,g.gen02,oeb03,oeb04,ima02,ima021,oeb13,oeb05,oeb912, 0 ogb912,
       oeb23,oeb24,oeb25,to_char(oeb15,'yyyy-mm-dd') as oeb15, to_char(oeb16,'yyyy-mm-dd') as oeb16,to_char(oebud13,'yyyy-mm-dd') as oebud13,oeaud02,oac02,oebud04,oebud05,
       oebud03,oeaoriu,ta_ima009,decode(ima37,'2','Y','N')       ,
       oebud01,ta_occ017,oebud10,ta_oeb12,oebud06,h.gen02 as CGEN02
       FROM oea_file a
        JOIN oeb_file b ON a.oea01 = b.oeb01
        JOIN occ_file c ON a.oea04 = c.occ01
        JOIN oac_file d ON a.oeaud02 = d.oac01
        JOIN ima_file e ON b.oeb04 = e.ima01
        LEFT JOIN gen_file g ON a.oea14 = g.gen01
        LEFT JOIN gen_file h ON h.gen01 = a.OEAORIU    
      where substr(ta_oeb12,12,2) between '00'  and '24'   
      and substr(oeb04,1,3) not in ('M34','M21')    
      and oea00 = '1' and oea49 in ('1','0') and (oea901 = 'N' OR oea901 IS NULL)    
      and oeaconf <> 'X' and oeb70 <> 'Y'    
      and (oea31 = 'K01' and nvl(oebud02,'N') <> 'N') 
      and oea02 = to_date('{date}','yyyy-mm-dd')
      {addsql}
      order by TA_OCC017,oeb04,OEB13 desc
      
    """
    logging.info(sql)
    return DBComector.executeQuery('tiptop-kv', sql)

def QuoteData(date,oeb04):
    addsql=""
    if oeb04 !="":
        addsql =" and oeb04 like '%"+ oeb04 +"%'"
    sql = f"""
      select oea01,to_char(oea02,'yyyy-mm-dd') as OEA02 ,oea04,occ02,oea14,g.gen02,oeb03,oeb04,ima02,ima021,oeb13,oeb05,oeb912, 0 ogb912,
       oeb23,oeb24,oeb25,to_char(oeb15,'yyyy-mm-dd') as oeb15, to_char(oeb16,'yyyy-mm-dd') as oeb16,to_char(oebud13,'yyyy-mm-dd') as oebud13,oeaud02,oac02,oebud04,oebud05,
       oebud03,oeaoriu,ta_ima009,decode(ima37,'2','Y','N')       ,
       oebud01,ta_occ017,oebud10,ta_oeb12,oebud06,h.gen02 as CGEN02
       FROM oea_file a
        JOIN oeb_file b ON a.oea01 = b.oeb01
        JOIN occ_file c ON a.oea04 = c.occ01
        JOIN oac_file d ON a.oeaud02 = d.oac01
        JOIN ima_file e ON b.oeb04 = e.ima01
        LEFT JOIN gen_file g ON a.oea14 = g.gen01
        LEFT JOIN gen_file h ON h.gen01 = a.OEAORIU    
      where substr(ta_oeb12,12,2) between '00'  and '24'   
      and substr(oeb04,1,3) not in ('M34','M21')    
      and oea00 = '1' and oea49 in ('1','0') and (oea901 = 'N' OR oea901 IS NULL)    
      and oeaconf <> 'X' and oeb70 <> 'Y'    
      and oea31 in ('K02','K140')
      and OEB15 = to_date('{date}','yyyy-mm-dd')
      {addsql}
      order by TA_OCC017,oeb04,OEB13 desc
      
    """
    logging.info(sql)
    return DBComector.executeQuery('tiptop-kv', sql)


def ShipData(oga41,date,sline):
    addsql =f""" and TA_OGA009 ='{sline}' """
    if sline =="":
        addsql=""
    sql = f"""
         select GEN02,OGB01,OGA032,OGB04,OGB06
     ,case when ogb17 ='N' then ogbud02 else TA_OGG05 end ogbud02,to_char(oga02,'mm-dd') oga02
     ,to_char(oga69,'mm-dd') oga69
     ,case when ogb17 ='N' then OGBUD08 else ta_ogg01 end as OGBUD08
    ,case when ogb17 ='N' then ogb912 else OGG12 end as OGB912
    ,case when ogb17 ='N' then ogb092 else ogg092 end ogb092 
        ,case when ogb17 ='N' then OGB910 else OGG10 end OGB910,TA_OCC014||TA_occ012 as TAOCC014,nvl(TA_OGA010,'') as TA_OGA021,OGA47
        from  kv.ogb_file b 
    inner join kv.oga_file a on a.oga01=ogb01 
    LEFT JOIN KV.OCC_FILE on OCC01 = OGA04  
    LEFT JOIN kv.ogg_file ON ogg01=ogb01 AND ogg03=ogb03 AND ogg20='1'
            LEFT JOIN KV.GEN_FILE G on GEN01 = OGAUD03	
    where ogb04 not like  'M%'   
    and  oga41 = '{oga41}' 
    and SUBSTR(ogb04,1, 1) <> 'M' 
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

def up_TAOGA021(sqltemp,sqllist):
    DBComector.execMany('tiptop-kv', sqltemp ,sqllist)
    
