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

def StockQuery(beh,sdate,edate,pn):
    addsql=""
    if pn:
       addsql = f""" and pr_no='{pn}' """
       
    sql = f"""
      SELECT PR_NO as PN,PR_NAME,FS=Case when left(car_no,1)='F' then '<font color="red" size="4"><b>氣</b></font>' else '水' end,SM_DATE
    ,PR_SIZE,case WHEN len(DEREMARK) = 8 then left(DEREMARK, 6) + 'FS' + right(DEREMARK, 2)
         else DEREMARK end  AS LOTNO ,count(barcode) AS PICS
        ,sum(PR_OKW) as PWET ,sum(PR_WEIGHT) as NWET,BEH_NO,IMG10=0
      FROM SMbarcode01 
      LEFT JOIN SMfactor ON barcode_en=SUBSTRING(BARCODE,9,1)
      LEFT JOIN ima_file ON ima_file.ima01 = SMbarcode01.PR_NO AND ima10 like 'C%' 
      where isnull(IM_SANO1,'')='' 
      and (pr_no like '1%' or pr_no like '5%')
      and sm_date>='{sdate}' and sm_date <='{edate}'
      and beh_no in ({beh})
      {addsql}
      group by SM_DATE
    ,case WHEN len(DEREMARK) = 8 then left(DEREMARK, 6) + 'FS' + right(DEREMARK, 2)
                    else DEREMARK end  
        ,pr_no,pr_name,PR_SIZE,beh_no,left(car_no,1)
    order by pr_no,SM_DATE
    """
    logging.info(sql)
    return DBComector.executeQuery('KV', sql)

def TTStock(pn,lotno):
    sql = f"""
      select IMG01,IMG02,IMD02,IMG03 || ' '||ime03 as IMG03,IMG04,IMG10,IMA02 from kv.img_file
    left join kv.imd_file on imd01=img02
    left join kv.ima_file on ima01=IMG01
    left join kv.ime_file on ime01=img02 and ime02=img03
    where img10 >0
    and img01='{pn}' and img04='{lotno}'
    """
    logging.info(sql)
    return DBComector.executeQuery('tiptop-kv', sql)

def TTStockQ(img05):
    sql = f"""
      select IMG01,IMG02,IMG03 || ' '||ime03 as IMG03,IMG04,IMG10 from kv.img_file
      left join kv.imd_file on imd01=img02
      left join kv.ime_file on ime01=img02 and ime02=img03
      where img10 >0
      and (img01 like '1%' or img01 like '2%' or img01 like '5%'  )
      and imd05='{img05}' 
      order by img01,img04
    """
    logging.info(sql)
    return DBComector.executeQuery('tiptop-kv', sql)
    
def SixQuery(beh,sdate,edate):
    sql = f"""
        SELECT at_link as WKNO,Pr_no as PN,PR_NAME,SM_DATE,PR_SIZE, DEREMARK AS LOTNO ,count(A.id) PICS,sum(pr_okw) PWET 
		
		FROM SMbarcode01 A with (nolock) 
		where isnull(IM_SANO1,'') <> '刪除' and A.beh_no in ({beh})
		and smb02 = 'A' and sm_date>='{sdate}'  
		and at_link like 'YS013%' 
		group by at_link,sm_date,Pr_no,Pr_name,Pr_Size,SM_DATE,beh_no,DEREMARK 
		order by at_link,Pr_no,sm_date 
    """
    return DBComector.executeQuery('KV', sql)
    #return DBComector.executeQuery('tiptop-test', sql)

def FrozenQuery(beh,sdate,edate,prdate,pn,qtype):
    psql=""
    if len(prdate)>0:
        psql =" and pr_date < '"+ prdate +" 00:00:00' "
    
    if pn:
        psql += " and pr_no = '"+ pn +"' "
        
    if qtype=="1":
        qsql="Case when left(car_no,1)='F' then '氣' else '水' end"
    else:
        qsql= "Case when left(car_no,1)='F' then '<font color=''red'' size=''4''><b>氣</b></font>' else '水' end "
    
    sql = f"""
        select  pr_no as PN,PR_NAME,FS={qsql},SM_DATE=convert(varchar(10),pr_date,121),PR_SIZE, DEREMARK AS LOTNO 
        , PICS =count(barcode),PWET= round(sum(case when ima25 in ('包','盒') then bmany else pr_okw end),0)
    ,NWET=sum(case when ima25 in ('包','盒') then bmany else PR_WEIGHT end) ,IMG10=0 from SMbarcode01 
        left join ima_file b on  pr_no=ima01
    where pr_no like '2%' 
    and isnull(im_sano1,'')=''
    and sm_date>='{sdate}' and sm_date <='{edate}'
    and beh_no in  ({beh})  
    {psql}
    group by pr_no,pr_name,ima25,DEREMARK,PR_SIZE,pr_date,sm_date,{qsql} order by pr_no,pr_date 
    """
    logging.info(sql)
    return DBComector.executeQuery('KV', sql)

def FrozenExcel(beh,sdate,edate,prdate,pn):
    psql=""
    if len(prdate)>0:
        psql =" and pr_date < '"+ prdate +" 00:00:00' "
    
    if pn:
        psql += " and pr_no = '"+ pn +"' "
        
    sql = f"""
        select  pr_no as PN,PR_NAME,FS=Case when left(car_no,1)='F' then '氣' else '水' end,SM_DATE=convert(varchar(10),pr_date,121),PR_SIZE, DEREMARK AS LOTNO , PICS =count(barcode)
        ,PWET=sum(case when ima25 in ('包','盒') then bmany else pr_okw end)
    ,NWET=sum(case when ima25 in ('包','盒') then bmany else PR_WEIGHT end) ,IMG10=0
     from SMbarcode01 
    where pr_no like '2%' 
    and isnull(im_sano1,'')=''
    and sm_date>='{sdate}' and sm_date <='{edate}'
    and beh_no in  ({beh})  
    {psql}
    group by pr_no,pr_name,DEREMARK,PR_SIZE,pr_date,sm_date,Case when left(car_no,1)='F' then '氣' else '水' end order by pr_no,pr_date 
    """
    logging.info(sql)
    return DBComector.executeQuery('KV', sql)
    
def getsfb01(beh,wodate):
    sql = f"""
        select max(sfb01) as SFB01 from sfb_file
        where sfb01 like '{beh}S015-{wodate}%'
    """
    logging.info(sql)
    #return DBComector.executeQuery('tiptop-test', sql)
    return DBComector.executeQuery('tiptop-kv', sql)

def sfefileinfo(pn):
    sql = f"""
        select BMB01,BMB03,0 as SFE16 from bmb_file 
        left join sfb_file on bmb01= sfb05
        where sfb01 in (
        select max(tc_sfe01) as tc_sfe01 from TC_SFE_FILE_BOX_V
        where TC_IMB01='{pn}'
        and tc_sfb13>sysdate-180)
    """
    return DBComector.executeQuery('tiptop-kv', sql)
    
def boxData(oga41,date):
    sql = f"""
        select Q.*,OGA01 as IMN01,t.sfb01 from ( select '1' picktype,case when ogb17 ='N' then ogbud02 else TA_OGG05 end ogbud02,oga01,to_char(oga02,'mm-dd') oga02,to_char(oga69,'mm-dd') oga69,ogb01,
                case when ogb17 ='N' then ogb912 else OGG12 end ogbud08,OCC02,ogb04,ogb06 || '   ' || ogb091 || ogg091 as ogb06,oga04,OGAPOST,case when ogb17 ='N' then ogb092 else ogg092 end ogb092 
                ,case when ogb17 ='N' then OGB910 else OGG10 end OGB910,'' as sfe01,0 as sfeqty
                ,case when ogb17 ='N' then OGB03 else OGG03 end as OGB03 from  kv.ogb_file b 
            inner join kv.oga_file a on a.oga01=ogb01 
            LEFT JOIN KV.OCC_FILE on OCC01 = OGA04  
            LEFT JOIN kv.ogg_file ON ogg01=ogb01 AND ogg03=ogb03 AND ogg20='1' 
            where (ogb04 like '%H' or ogb04 in ('2DL4001P','2DL4101P'))  
            and  oga41 = '{oga41}' 
            and SUBSTR(ogb04,1, 1) <> 'M' 
            and (ogb17 = 'N' or (ogb17 = 'Y' AND ta_ogg01>0)) 
                    and (ogaconf <>'X' or (ogaconf ='X' and OGA01 LIKE '__503%')) 
                    and oga69 >=TO_date('{date}','yyyy-mm-dd') 
            union all 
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
                    and SUBSTR(imm01,2,4) in ('M040','M041','M045') 
             ) Q  
             left join kv.ogbimn_file t on q.oga01=t.imn01 and q.ogb03=t.imn02
             order by  ogb04 
            
    """
    logging.info(sql)
    return DBComector.executeQuery('tiptop-kv', sql)

def pickdata(oga41,date):
    #date_obj = datetime.strptime(date, "%Y-%m-%d")
    # 减去一天
    sfb13 = 1
    #new_date = date_obj - timedelta(days=1)
    #sdate = new_date.strftime("%Y-%m-%d")
    if oga41=="C10023":
        sql = f"""
        select  b.TC_IMB01 as tc_sfe07 ,  tc_sfe10,tc_ima02 
        , sum(tc_sfe16) as tc_sfe16,to_char(tc_sfb13, 'mm-dd') as tc_sfb13  from kv.TC_SFE_FILE_V a 
        left join kv.tc_imb_file b on tc_imb02 = tc_sfe07 and tc_imb05 like 'A%' 
        left join kv.ima_file on ima01 = tc_sfe07 
        where tc_sfb13 >= sysdate-30
        and tc_sfpud06 = 'Y' and Tc_sfe07 not like 'M%' 
        and sfbud04='{oga41}'   
        group by b.TC_IMB01,tc_sfe10,tc_ima02,to_char(tc_sfb13, 'mm-dd')
        order by b.TC_IMB01,tc_sfe10
        """
    
    else:    
        sql = f"""
        
        select  b.TC_IMB01 as tc_sfe07 ,  tc_sfe10,tc_ima02 
        , sum(tc_sfe16) as tc_sfe16,to_char(tc_sfb13, 'mm-dd') as tc_sfb13  from kv.TC_SFE_FILE_V a 
        left join kv.tc_imb_file b on tc_imb02 = tc_sfe07 and tc_imb05 like 'A%' 
        left join kv.ima_file on ima01 = tc_sfe07 
        where tc_sfb13 >= TO_date('{date}','yyyy-mm-dd') 
        and tc_sfpud06 = 'Y' and Tc_sfe07 not like 'M%' 
        and sfbud04='{oga41}'   
        group by b.TC_IMB01,tc_sfe10,tc_ima02,to_char(tc_sfb13, 'mm-dd')
        order by b.TC_IMB01,tc_sfe10
        """
    return DBComector.executeQuery('tiptop-kv', sql)
    
def shippingUp(data):
    sql = f"""
        update SAGOOD set GOODprint ='Y' ,PRINTtime=getdate()
        where
        SAGOOD_no in ({data})
        and GOODprint='N'
    """
    DBComector.executeSQL('KV', sql)