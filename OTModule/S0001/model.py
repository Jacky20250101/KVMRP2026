from model import base
from DBConnect import DBComector
import logging, datetime
log_filename = 'APIScan-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\test\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')
                        
def getOGA(oga01): 
    
    sql=f"""
    SELECT  oga01,to_char(OGA02,'yyyy/mm/dd') OGA02,to_char(OGA69,'yyyy/mm/dd') OGA69,oga04,oga43,ogaud03,ogaud04,OCC02,OAO06|| case when ta_oga015 is null then '' else '#'||ta_oga015 end as OAO06,oga41,ta_oga009,GED02 
    ,g1.gen02 AS OGAUD03_DESC,g2.gen02 AS OGAUD04_DESC FROM oga_file 
    LEFT JOIN oao_file ON oao01=oga01 AND oao03='1' 
    LEFT JOIN occ_file ON occ01=oga04
    LEFT JOIN ged_file ON ged01=oga43
    LEFT JOIN gen_file g1 ON g1.gen01=ogaud03 
    LEFT JOIN gen_file g2 ON g2.gen01=ogaud04  
    WHERE oga01 ='{oga01}'
    ORDER BY oga01
    """
    return DBComector.executeQuery('tiptop-kv', sql)
    
def getIMM(oga01,imm01): 
    
    sql=f"""
    
    SELECT  oga01,oga02,oga69,oga04,oga43,ogaud03,ogaud04,oao06,oga41,TA_OGA009,occ02,g1.gen02 as OGAUD03_DESC,g2.gen02 as OGAUD04_DESC,GED02,occud03 FROM 
    (
    SELECT imm01 oga01, to_char(imm02,'yyyy/mm/dd') oga02, to_char(immud13,'yyyy/mm/dd') oga69,ta_imm002 oga04,ta_imm003 oga43,ta_imm004 ogaud03,ta_imm005 ogaud04
    ,imm09||case when immud06 is null then '' else '#'||immud06 end as oao06,ta_imm001 oga41,'' TA_OGA009 FROM imm_file 
    WHERE imm01 ='{imm01}'
    UNION ALL
    SELECT  imnud06,to_char(imm02,'yyyy/mm/dd'),to_char(immud13,'yyyy/mm/dd') as oga69, imnud04,ta_imm003,ta_imm004,ta_imm005,imm09||case when immud06 is null then '' else '#'||immud06 end as imm09,ta_imm001,'' TA_OGA009
    FROM imm_file 
    left JOIN (select distinct imnud04,imn01,imnud06 from imn_file where imn01='{imm01}' AND imnud06='{oga01}' ) TT2 on TT2.imn01=imm01  
    WHERE imm01 ='{imm01}'
    ) TT1 
    LEFT JOIN occ_file ON occ01=oga04
    LEFT JOIN ged_file ON ged01=oga43
    LEFT JOIN gen_file g1 ON g1.gen01=ogaud03 
    LEFT JOIN gen_file g2 ON g2.gen01=ogaud04  
    ORDER BY oga01


    """
    return DBComector.executeQuery('tiptop-kv', sql)
    
def getFormno(pf02):
    sql =f"""
        select PF01 from kv.dbo.PickForm where PF02='{pf02[:5]}'
        """
    logging.info(sql)
    return DBComector.executeQuery('KV125', sql)    
    
def getOGB(oga01): 
    
    sql=f"""
    SELECT  ogb01,ogb04,ogb06,Ogbud02,sum(Ogbud08) as Ogbud08,Ogb913 ,Ogb092,sum(Ogb912) as Ogb912,imnud06,imnud01,ogg09 FROM (

    SELECT  ogb01,ogb04,ogb06,Ogbud02,Ogbud08,Ogb913||' '||ta_ima019 ||' '|| ime03 as Ogb913,Ogb092,Ogb912,ogb01 as imnud06,oao06 as imnud01,ogb09 as ogg09 FROM ogb_file
    left join oao_file on oao03=ogb03 and oao05='2'  and oao01=ogb01 
    LEFT JOIN ima_file ON ogb04=ima01 
    left join ime_file  on ime01 =ogb09 and ime02=ogb091
    WHERE ogb01 ='CX501-25090106'  
    AND ogb17 ='N' 
    and not ogb04 in ('M3401001','M3402001')
    UNION ALL 
    SELECT  ogb01,ogb04,ogb06,TA_OGG05,ta_ogg01,Ogb913||' '||ta_ima019 ||' '|| ime03 as Ogb913 ,Ogg092,Ogg12-(case when TA_OGG06='P3' then ta_ogg02*3 else 0 end) as Ogg12,ogb01 as imnud06,oao06 as imnud01,ogg09 FROM ogb_file
    left join oao_file on oao03=ogb03 and oao05='2'  and oao01=ogb01 
    LEFT JOIN ogg_file ON ogg01=ogb01 AND ogg03=ogb03 AND ogg20='1' AND ta_ogg01>0 
    LEFT JOIN ima_file ON ogb04=ima01  
    left join ime_file  on ime01 =ogg09 and ime02=ogg091
    WHERE ogb01 ='{oga01}'  
    AND ogb17 ='Y' 
    AND ta_ogg01>0 
    and not ogb04 in ('M3401001','M3402001')
    ) TT1 
    group by ogb01,ogb04,ogb06,Ogbud02,ogb913,ogb092,imnud06,imnud01,ogg09 
    ORDER BY ogb01,ogb04,ogb092 

    """
    return DBComector.executeQuery('tiptop-kv', sql)

def getIMN(oga01,imn01): 
    
    sql=f"""
    SELECT  ogb01,ogb04,ogb06,Ogbud02,sum(Ogbud08) as Ogbud08,Ogb913 ,Ogb092,sum(Ogb912) as Ogb912,imnud06,imnud01,ogg09 FROM (
        SELECT  imn01 ogb01,Imn03 ||' '||tc_imb02 as ogb04,ima02 ogb06,Imnud05 Ogbud02,Imnud10 Ogbud08,Imn33||' '||ta_ima019 ||' '|| ime03 as Ogb913,Imn06 Ogb092,Imn32-(case when Imnud02='P3' then Imnud12*3 else 0 end) as OGB912,imn01 as IMNUD06,'' IMNUD01,imn04 OGG09 FROM imn_file
        LEFT JOIN ima_file ON Imn03=ima01
        left join kv.tc_imb_file b1 on Imn03 = b1.tc_imb01 and tc_imb05 ='A1' and tc_imb01 like '%H'
        left join ime_file  on ime01 =imn04 and ime02=imn16
        WHERE imn01 ='{imn01}' and not Imnud05 is null 
        UNION ALL
        SELECT  imn01,Imn03,ima02,Imnud05,Imnud10,Imn33||' '||ta_ima019 ||' '|| ime03 as Ogb913,Imn06,Imn32-(case when Imnud02='P3' then Imnud12*3 else 0 end) as Ogb912,imnud06,imnud01,imn04 FROM imn_file
        LEFT JOIN ima_file ON Imn03=ima01  
        left join ime_file  on ime01 =imn04 and ime02=imn16
        WHERE imn01 ='{imn01}' and imnud06 ='{oga01}' and not Imnud05 is null 
        UNION ALL
        SELECT  imn01,Imn03,ima02,Imnud02,Imnud12,Imn33||' '||ta_ima019 ||' '|| ime03 as Ogb913,Imn06,Imn32,imn01 as imnud06,'',imn04 FROM imn_file
        LEFT JOIN ima_file ON Imn03=ima01  
        left join ime_file  on ime01 =imn04 and ime02=imn16
        WHERE imn01 ='{imn01}'  and not Imnud02 is null and Imnud02 not in ('I','N')
        UNION ALL
        SELECT  imn01,Imn03,ima02,Imnud02,Imnud12,Imn33||' '||ta_ima019 ||' '|| ime03 as Ogb913,Imn06,Imn32,imnud06,imnud01,imn04 FROM imn_file
        LEFT JOIN ima_file ON Imn03=ima01  
        left join ime_file  on ime01 =imn04 and ime02=imn16
        WHERE imn01 ='{imn01}' and imnud06 ='{oga01}' and not Imnud02 is null and Imnud02 not in ('I','N')
        ) TT1 
        where not ogb04 in ('M3401001','M3402001')
        group by ogb01,ogb04,ogb06,Ogbud02,ogb913,ogb092,imnud06,imnud01,ogg09 
        ORDER BY ogb01,ogb04,ogb092 

    """
    logging.info(sql)
    return DBComector.executeQuery('tiptop-kv', sql)
    
def getimnud06(imn01):
    sql = f"""
        select IMN01,IMNUD06 from kv.imn_file where imn01='{imn01}'
        GROUP BY IMN01,IMNUD06 
    """
    logging.info(sql)
    return DBComector.executeQuery('tiptop-kv', sql)
    #return DBComector.executeDF('KV', sql)
    
def getordquot(odno):
    sql = """
        
        SELECT compname, d.compaddr, d.offtel1 AS comtel, d.fax AS comfax, puquotno=a.odquotno,
               a.taxtype, a.paycode, vendno=a.custno, c.custname AS vendname,
               dodt=convert(varchar(10),a.dodt,121), a.shipaddr, sortno, b.partno, b.partdesc, b.sizes, qty, b.oprice,
               b.osum, a.psum AS Tpsum, a.otot AS Tosum, a.otax, a.osum AS Posum,
               a.remark AS dremark, b.remark, f.typedesc, b.unit, g.paydesc,
               c.offtel1, c.fax, c.shipaddr, c.connectman, h.fname AS dobyname,
               h.movetel, area2, areaname= pvalue,vendtel=c.offtel1 ,vendfax=c.fax,b.remark ,hremark=a.remark
        FROM aodordquoth a WITH (NOLOCK)
        INNER JOIN aodordquoti b WITH(NOLOCK) ON a.odquotno = b.odquotno
        LEFT JOIN aaccust c WITH(NOLOCK) ON c.custno = a.custno AND c.compid = a.compid
        LEFT JOIN asycompany d WITH(NOLOCK) ON d.compid = a.compid
        LEFT JOIN abaproddocu e WITH(NOLOCK) ON e.partno = b.partno AND e.compid = a.compid
        LEFT JOIN abaparttype f WITH(NOLOCK) ON f.parttype = e.parttype
        LEFT JOIN aodpayh g WITH(NOLOCK) ON g.paycode = c.paycode
        LEFT JOIN asyuser h WITH(NOLOCK) ON a.doby = h.userno AND h.compid = a.compid
        LEFT JOIN asypara i WITH(NOLOCK) ON i.parano = area2 AND typeno='area'
        where a.odquotno ='QU230608001'
    """
    return DBComector.executeQuery('KV', sql)
    #return DBComector.executeDF('KV', sql)


def shipList(oga41,oga69,status):
    #add = {'P1':'123'}
    sql = f"""
    select * from ( 
    select ogaud03_desc,OGAUD04_DESC,oga41,TA_OGA015,OGA47,sum(ogb915) as ogb915,0 as OGBTOT from (
        select 
        OGA01,OGA41,OGA47,TO_CHAR(oga02,'yyyy-mm-dd') OGA02,OGA04,OCC02 OCC04_DESC,GENA.GEN02 OCC14_DESC,
        GED02 OGA43_DESC,
        GENB.GEN02 OGAUD03_DESC,
        GENC.GEN02 OGAUD04_DESC,
        GEND.GEN02 TA_OGA007_DESC,
        (select sum(ogbud08) OGB915 FROM(
        select ogb01,ogbud08 from OGB_FILE
        where
        ogb17 = 'N'
        and SUBSTR(ogb04,1, 1) <> 'M'
        Union All
        select ogb01,ta_ogg01 from OGB_FILE
        LEFT JOIN ogg_file ON ogg01=ogb01 AND ogg03=ogb03 AND ogg20='1'
        where
        ogb17 = 'Y'
        AND ta_ogg01>0
        and SUBSTR(ogb04,1, 1) <> 'M') aa
        where
        aa.OGB01 = OGAA.OGA01) OGB915,
        case 
        when ogaud02 = 'T' then '已確認T'
        when ogaud02 = 'Y' then '已印表Y'
        when ogaud02 = 'C' then '已出庫C'
        else '未確認N'
        end OGAUD02,
        OGAPOST,
        GENE.GEN02 OGAORIU,
        TA_OCC012,
        TA_OCC017,ta_oga015,ta_oga016
        from KV.oga_file OGAA
        LEFT JOIN KV.OCC_FILE on OCC01 = OGA04
        LEFT JOIN KV.GEN_FILE GENA on GENA.GEN01 = OCC04
        LEFT JOIN KV.GED_FILE on GED01 = OGA43
        LEFT JOIN KV.GEN_FILE GENB on GENB.GEN01 = OGAUD03
        LEFT JOIN KV.GEN_FILE GENC on GENC.GEN01 = OGAUD04
        LEFT JOIN KV.GEN_FILE GEND on GEND.GEN01 = TA_OGA007
        LEFT JOIN KV.GEN_FILE GENE on GENE.GEN01 = OGAORIU
        where  1=1
        and (ogaconf <>'X' or (ogaconf ='X' and OGA01 LIKE '__503%'))
        and OGA02 =TO_date('{oga69}','yyyy-mm-dd')
       
        Union All
        select 
        imm01,ta_imm001,ta_imm006,TO_CHAR(imm02,'yyyy-mm-dd') oga02,ta_imm002,OCC02 occ04_desc
				,GENA.GEN02 occ14_desc,
        GED02 oga43_desc,
        GENB.GEN02 ogaud03_desc,
        GENC.GEN02 ogaud04_desc,
        GEND.GEN02 ta_oga007_desc,
        (select sum(IMNUD10) from IMN_FILE
        where
        IMN01 = IMM01
        and SUBSTR(imn03, 1, 1) <> 'M') OGB915,
        case 
        when TA_IMM009 = 'T' then '已確認T'
        when TA_IMM009 = 'Y' then '已印表Y'
        when TA_IMM009 = 'C' then '已出庫C'
        else '未確認N'
        end OGAUD02,
        IMM03,
        GENE.GEN02 IMMORIU,
        TA_OCC012,
        TA_OCC017,
        immud06,ta_imm018
        from KV.imm_file
        LEFT JOIN KV.OCC_FILE on OCC01 = TA_IMM002
        LEFT JOIN KV.GEN_FILE GENA on GENA.GEN01 = OCC04
        LEFT JOIN KV.GED_FILE on GED01 = TA_IMM003
        LEFT JOIN KV.GEN_FILE GENB on GENB.GEN01 = TA_IMM004
        LEFT JOIN KV.GEN_FILE GENC on GENC.GEN01 = TA_IMM005
        LEFT JOIN KV.GEN_FILE GEND on GEND.GEN01 = TA_IMM011
        LEFT JOIN KV.GEN_FILE GENE on GENE.GEN01 = IMMORIU
        where  1=1
        and IMM02 =TO_date('{oga69}','yyyy-mm-dd')
        and immconf <>'X'
        and SUBSTR(imm01,2,4) in ('M040','M041','M045')
        )Q
        left join oac_file on oac01= oga41
        where  ogaud03_desc is not null 
        and ogb915 > 0
        group by ogaud03_desc,OGAUD04_DESC,oga41,TA_OGA015,OGA47
        
        )W
        PIVOT (
    SUM(ogb915) FOR OGA41 IN ('C10119' as "C10119",'A40567' as "A40567",'C10124' as "C10124",'C10021' as "C10021",'C10001' as "C10001",'C20003' as "C20003",'C10023' as "C10023")
    
    ) order by ogaud03_desc """
    #logging.info(sql)
    #return DBComector.executeQuery2('tiptop-kv', sql)
    #return DBComector.executeQuery('tiptop-kv', sql, add)
    return DBComector.executeQuery('tiptop-kv', sql)

def PickDate(oga41,oga69,status):
    #add = {'P1':'123'}
    sql = f"""
    select * from ( 
    select ogaud03_desc,OGAUD04_DESC,oga41,TA_OGA015,OGA47,sum(ogb915) as ogb915,0 as OGBTOT from (
        select 
        OGA01,OGA41,OGA47,TO_CHAR(oga02,'yyyy-mm-dd') OGA02,OGA04,OCC02 OCC04_DESC,GENA.GEN02 OCC14_DESC,
        GED02 OGA43_DESC,
        GENB.GEN02 OGAUD03_DESC,
        GENC.GEN02 OGAUD04_DESC,
        GEND.GEN02 TA_OGA007_DESC,
        (select sum(ogbud08) OGB915 FROM(
        select ogb01,ogbud08 from OGB_FILE
        where
        ogb17 = 'N'
        and SUBSTR(ogb04,1, 1) <> 'M'
        Union All
        select ogb01,ta_ogg01 from OGB_FILE
        LEFT JOIN ogg_file ON ogg01=ogb01 AND ogg03=ogb03 AND ogg20='1'
        where
        ogb17 = 'Y'
        AND ta_ogg01>0
        and SUBSTR(ogb04,1, 1) <> 'M') aa
        where
        aa.OGB01 = OGAA.OGA01) OGB915,
        case 
        when ogaud02 = 'T' then '已確認T'
        when ogaud02 = 'Y' then '已印表Y'
        when ogaud02 = 'C' then '已出庫C'
        else '未確認N'
        end OGAUD02,
        OGAPOST,
        GENE.GEN02 OGAORIU,
        TA_OCC012,
        TA_OCC017,ta_oga015,ta_oga016
        from KV.oga_file OGAA
        LEFT JOIN KV.OCC_FILE on OCC01 = OGA04
        LEFT JOIN KV.GEN_FILE GENA on GENA.GEN01 = OCC04
        LEFT JOIN KV.GED_FILE on GED01 = OGA43
        LEFT JOIN KV.GEN_FILE GENB on GENB.GEN01 = OGAUD03
        LEFT JOIN KV.GEN_FILE GENC on GENC.GEN01 = OGAUD04
        LEFT JOIN KV.GEN_FILE GEND on GEND.GEN01 = TA_OGA007
        LEFT JOIN KV.GEN_FILE GENE on GENE.GEN01 = OGAORIU
        where  1=1
        and (ogaconf <>'X' or (ogaconf ='X' and OGA01 LIKE '__503%'))
        and oga69 =TO_date('{oga69}','yyyy-mm-dd')
       
        Union All
        select 
        imm01,ta_imm001,ta_imm006,TO_CHAR(imm02,'yyyy-mm-dd') oga02,ta_imm002,OCC02 occ04_desc
				,GENA.GEN02 occ14_desc,
        GED02 oga43_desc,
        GENB.GEN02 ogaud03_desc,
        GENC.GEN02 ogaud04_desc,
        GEND.GEN02 ta_oga007_desc,
        (select sum(IMNUD10) from IMN_FILE
        where
        IMN01 = IMM01
        and SUBSTR(imn03, 1, 1) <> 'M') OGB915,
        case 
        when TA_IMM009 = 'T' then '已確認T'
        when TA_IMM009 = 'Y' then '已印表Y'
        when TA_IMM009 = 'C' then '已出庫C'
        else '未確認N'
        end OGAUD02,
        IMM03,
        GENE.GEN02 IMMORIU,
        TA_OCC012,
        TA_OCC017,
        immud06,ta_imm018
        from KV.imm_file
        LEFT JOIN KV.OCC_FILE on OCC01 = TA_IMM002
        LEFT JOIN KV.GEN_FILE GENA on GENA.GEN01 = OCC04
        LEFT JOIN KV.GED_FILE on GED01 = TA_IMM003
        LEFT JOIN KV.GEN_FILE GENB on GENB.GEN01 = TA_IMM004
        LEFT JOIN KV.GEN_FILE GENC on GENC.GEN01 = TA_IMM005
        LEFT JOIN KV.GEN_FILE GEND on GEND.GEN01 = TA_IMM011
        LEFT JOIN KV.GEN_FILE GENE on GENE.GEN01 = IMMORIU
        where  1=1
        and immud13 =TO_date('{oga69}','yyyy-mm-dd')
        and immconf <>'X'
        and SUBSTR(imm01,2,4) in ('M040','M041','M045')
        )Q
				left join oac_file on oac01= oga41
				where  ogaud03_desc is not null 
				and ogb915 > 0
				group by ogaud03_desc,OGAUD04_DESC,oga41,TA_OGA015,OGA47
                
                )W
				PIVOT (
    SUM(ogb915) FOR OGA41 IN ('C10119' as "C10119",'A40567' as "A40567",'C10124' as "C10124",'C10021' as "C10021",'C10001' as "C10001",'C20003' as "C20003",'C10023' as "C10023")
    
    ) order by ogaud03_desc """
    #logging.info(sql)
    #return DBComector.executeQuery2('tiptop-kv', sql)
    #return DBComector.executeQuery('tiptop-kv', sql, add)
    return DBComector.executeQuery('tiptop-kv', sql)

def Up_log(sql):
    
    DBComector.executeSQL('KV', sql)

def pickOk(OGAUD02):
    sql = """
        update OGA_FILE set OGAUD02 = 'T'
        where
        oga01 in ("""+OGAUD02+""")
        and (OGAUD02 is null or OGAUD02='N')
    """
    DBComector.executeSQL('tiptop-kv', sql)
    sql = """
        update IMM_FILE set TA_IMM009 = 'T'
        where
        IMM01 in (""" + OGAUD02 + """)
        and (TA_IMM009 is null or TA_IMM009 ='N' )
    """
    DBComector.executeSQL('tiptop-kv', sql)

def pickList(en,date,form):
    add = {'en': en, 'date': date, 'form': form}
    sql = """
    SELECT ogb01,ogb04,sum(ogbud08) as ogbud08,ogbud02,ogb092 FROM (
        --出貨單+不含多倉儲
        SELECT ogb01,ogb04,ogbud08,ogbud02,ogb092 FROM ogb_file
        LEFT JOIN oga_file ON oga01=ogb01 
        WHERE 
        oga41='{en}'
        AND oga69 =TO_date('{date}','yyyy-mm-dd')
        AND ogb01 in ({form})
        AND ogaud02 in ('T','Y')
        AND substr(ogb04,1,1) <> 'M'
        AND ogb17='N'
        Union All
        --出貨單+含多倉儲
        SELECT ogb01,ogb04,ta_ogg01,ta_ogg05,ogg092 FROM ogb_file
        LEFT JOIN ogg_file ON ogg01=ogb01 AND ogg03=ogb03 AND ogg20='1' AND ta_ogg01>0
        LEFT JOIN oga_file ON oga01=ogb01 
        WHERE 
        oga41 = '{en}'
        AND oga69 =TO_date('{date}','yyyy-mm-dd')
        AND ogb01 in ({form})
        AND ogaud02 in ('T','Y')
        AND substr(ogb04,1,1) <> 'M'
        AND ogb17='Y'
        AND ta_ogg01>0
        Union All
        --調撥單
        SELECT imn01,imn03,imnud10,imnud05,imn06 FROM imn_file
        LEFT JOIN imm_file ON imm01=imn01 
        WHERE 
        ta_imm001 = '{en}'
        AND immud13 =TO_date('{date}','yyyy-mm-dd')
        AND imn01 in ({form})
        AND ta_imm009 in ('T','Y')
        AND SUBSTR(imm01,2,4) in ('M040','M041','M045')
        AND substr(imn03,1,1) <> 'M'
        AND not Imnud05 is null
        Union All
        --含有零散併單
        SELECT ta_imm020 as imn01,imn03,imnud10,imnud05,imn06 FROM imn_file
        LEFT JOIN imm_file ON imm01=imn01 
        WHERE 
        ta_imm001 = '{en}'
        AND immud13 =TO_date('{date}','yyyy-mm-dd')
        AND ta_imm020 in ({form})
        AND ta_imm009 in ('T','Y')
        AND SUBSTR(imm01,2,4) in ('M040')
        AND substr(imn03,1,1) <> 'M'
        AND not Imnud05 is null
        AND ta_imm020 like '%M%'
        Union All
        --有客戶訂單調撥
        SELECT imnud06,imn03,imnud10,imnud05,imn06 FROM imn_file
        LEFT JOIN imm_file ON imm01=imn01 
        WHERE 
        ta_imm001 = '{en}'
        AND immud13 =TO_date('{date}','yyyy-mm-dd') 
        AND imn01 in ({form})
        AND ta_imm009 in ('T','Y')
        AND SUBSTR(imm01,2,4) in ('M041','M045')
        AND not imnud06 is null
        AND substr(imn03,1,1) <> 'M'
        AND not Imnud05 is null
    ) TT1 group by ogb01,ogb04,ogbud02,ogb092 order by ogb01
    """.format(**add)
    return DBComector.executeQuery2('tiptop-kv', sql)

def pickPrint(OGAUD02):
    sql = """
        update OGA_FILE set OGAUD02 = 'Y'
        where
        oga01 in ("""+OGAUD02+""")
        and OGAUD02 = 'T'
    """
    DBComector.executeSQL('tiptop-kv', sql)

    sql = """
        update IMM_FILE set TA_IMM009 = 'Y'
        where
        IMM01 in (""" + OGAUD02 + """)
        and TA_IMM009 = 'T'
    """
    DBComector.executeSQL('tiptop-kv', sql)

def CancelPrint(OGAUD02):
    sql = """
        update OGA_FILE set OGAUD02 = ''
        where
        oga01 in ("""+OGAUD02+""")
        and OGAUD02 = 'Y'
    """
    DBComector.executeSQL('tiptop-kv', sql)

    sql = """
        update IMM_FILE set TA_IMM009 = ''
        where
        IMM01 in (""" + OGAUD02 + """)
        and TA_IMM009 = 'Y'
    """
    DBComector.executeSQL('tiptop-kv', sql)

def ToDoList_s(OGB01):
    add = {'P1': OGB01}
    sql = """
        select * FROM(
            select * FROM(
                select OGB01,OGB03,OGB04,IMA02,OGB09,OGB091,OGB092,OGB910,OGB912,OGBUD02,OGBUD08,null IMNUD06 from OGB_FILE
                LEFT JOIN IMA_FILE on IMA01 = OGB04
                where
                ogb17 = 'N'
                Union All
                select OGB01,OGB03,OGB04,IMA02,OGG09,OGG091,OGG092,OGG10,OGG12,TA_OGG05,ta_ogg01,null IMNUD06 from OGB_FILE
                LEFT JOIN ogg_file ON ogg01=ogb01 AND ogg03=ogb03 AND ogg20='1'
                LEFT JOIN IMA_FILE on IMA01 = OGB04
                where
                ogb17 = 'Y'
            ) aa
            where
            aa.OGB01 = :P1
            Union All
            select IMN01,IMN02,IMN03,IMA02,IMN04,IMN05,IMN06,IMN30,IMN32,IMNUD05,IMNUD10,IMNUD06 from IMN_FILE
            LEFT JOIN IMA_FILE ON IMA01 = IMN03
            where
            IMN01 = :P1
        ) Q
		ORDER BY Q.OGB01,OGB03,OGB04,Q.OGB09,Q.OGB092
    """
    return DBComector.executeQuery('tiptop-kv', sql, add)