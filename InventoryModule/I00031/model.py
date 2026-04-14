from model import base
from DBConnect import DBComector
import json,threading,time,datetime
import logging

log_filename = 'APIScan-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\python\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')

def imsatempDel(form,site):
    parm = [site,form]
    sql = """
        delete from imsatemp where sm_no=? and Saout_no=?
    """
    DBComector.executeSQL('KV', sql, parm)


def ToGroupList(form, site,oga02):
    parm = [form, site]
    
    sql = f"""
        insert into imsatemp 
        (sm_no,docno,pr_no,pr_name,pr_pack,pr_weight,pr_water,pr_okw,pr_packun,pr_priceun,stock_no,saout_no,heirship,lotship,oga02,sysdate) 
        
        select DISTINCT s.sm_no,aa.DOCNO,SUBSTRING(aa.BARCODE, 0,9) pr_no,bb.pr_name,pr_pack=count(SUBSTRING(aa.BARCODE, 0,9)) 
        ,pr_weight=sum(bb.PR_WEIGHT) , pr_water=sum(bb.PR_WATER) , pr_okw=sum(bb.PR_OKW) 
		,pr_packun=ima907,pr_priceun=ima908,stock_no=ima35
		,saout_no=aa.IM_SANO1,heirship=bb.PR_SIZE
        ,lotship=case when len(DEREMARK)=10 then DEREMARK else CONVERT(varchar(100),sm_date, 12)+case when len(CAR_NO)>=2 
		then car_no 
		else tt_facno end end ,oga02='{oga02}',sysdate=getdate()
        from ITFILE_D aa
        left join SMfactor s on s.barcode_en= '{site}'
        left join ima_file i on i.ima01 =left (aa.BARCODE,8)
        LEFT JOIN ITFILE_M ITF_M on aa.ISEQ = ITF_M.ISEQ,
        SMbarcode01 bb 
        where
        aa.BARCODE = bb.BARCODE
        and aa.IM_SANO1 = bb.IM_SANO1
        and aa.IS_DEL = 0
        and aa.IM_SANO1 = '{form}'
        and FACTORY_NO = '{site}'
        GROUP BY SUBSTRING(aa.BARCODE, 0,9),aa.DOCNO,bb.pr_name,bb.PR_SIZE,bb.sm_date
		,SUBSTRING(aa.BARCODE,9,1),tt_facno,s.sm_no
		,ima907,ima908,ima35,aa.IM_SANO1,CAR_NO,DEREMARK
        """
    logging.info(sql)
    return DBComector.execSQL('KV',sql)
    

def Insimsatemp1(form, site,oga02,xmlstr):
    parm = [form, site]
    
    sql = f"""
        declare  @xml xml ='{xmlstr}'
        select X.Y.value('imn01[1]', 'VARCHAR(20)') as imn01,X.Y.value('imnud06[1]', 'VARCHAR(20)') as imnud06 
		,DOC_TYPE=pf01 into #temptable  from  @xml.nodes('IMNlist/Item') as X(Y)
		left join PickForm b on left(X.Y.value('imnud06[1]', 'VARCHAR(20)'),5)=pf02        
        insert into imsatemp1 
        (sm_no,docno,pr_no,pr_name,pr_pack,pr_weight,pr_water,pr_okw,pr_packun,pr_priceun,stock_no,heirship,saout_no,imnud06,lotship,oga02,sysdate) 
        
        select DISTINCT s.sm_no,aa.DOCNO,SUBSTRING(aa.BARCODE, 0,9) pr_no,bb.pr_name,pr_pack=count(SUBSTRING(aa.BARCODE, 0,9)) 
        ,pr_weight=sum(bb.PR_WEIGHT) , pr_water=sum(bb.PR_WATER) , pr_okw=sum(bb.PR_OKW) 
		,pr_packun=ima907,pr_priceun=ima908,stock_no=ima35
		,heirship=bb.PR_SIZE ,saout_no=t.imn01,t.imnud06
        ,lotship=case when len(DEREMARK)=10 then DEREMARK else CONVERT(varchar(100),sm_date, 12)+case when len(CAR_NO)>=2 
		then car_no 
		else tt_facno end end  ,oga02='{oga02}',sysdate=getdate()
        from ITFILE_D aa
        inner join #temptable t on aa.DOCNO =right (imnud06,4) and aa.DOC_TYPE =t.DOC_TYPE
        left join SMfactor s on s.barcode_en= '{site}'
        left join ima_file i on i.ima01 =left (aa.BARCODE,8)
        
        LEFT JOIN ITFILE_M ITF_M on aa.ISEQ = ITF_M.ISEQ,
        SMbarcode01 bb 
        where
        aa.BARCODE = bb.BARCODE
        and aa.IM_SANO1 = bb.IM_SANO1
        and aa.IS_DEL = 0
        and FACTORY_NO = '{site}'
        and aa.CR_DATE >=getdate()-25
        GROUP BY SUBSTRING(aa.BARCODE, 0,9),aa.DOCNO,bb.pr_name,bb.PR_SIZE,bb.sm_date
		,SUBSTRING(aa.BARCODE,9,1),tt_facno,s.sm_no
		,ima907,ima908,ima35,aa.IM_SANO1,t.imn01,t.imnud06,CAR_NO,DEREMARK
        
        IF OBJECT_ID('tempdb..#temptable') IS NOT NULL
            DROP TABLE #temptable
                            
        """
    logging.info(sql)
    DBComector.execSQL('KV',sql)
    
    
def ToGroupList_back(form, site):
    parm = [form, site]
    sql = """
        select DISTINCT(SUBSTRING(aa.BARCODE, 0,9)) pr_no,aa.DOCNO,aa.DOC_TYPE,bb.pr_name,count(SUBSTRING(aa.BARCODE, 0,9)) aa1,
        sum(bb.PR_WEIGHT)aa2, sum(bb.PR_WATER)aa3, sum(bb.PR_OKW)aa4,bb.PR_SIZE,bb.sm_date,SUBSTRING(aa.BARCODE,9,1) as b1,
        CONVERT(varchar(100),sm_date, 12) p 
        from ITFILE_D aa
        LEFT JOIN ITFILE_M ITF_M on aa.ISEQ = ITF_M.ISEQ,
        SMbarcode01 bb 
        where
        aa.BARCODE = bb.BARCODE
        and aa.IM_SANO1 = bb.IM_SANO1
        and aa.IS_DEL = 0
        and aa.IM_SANO1 = ?
        and FACTORY_NO = ?
        GROUP BY SUBSTRING(aa.BARCODE, 0,9),aa.DOCNO,aa.DOC_TYPE,bb.pr_name,bb.PR_SIZE,bb.sm_date,SUBSTRING(aa.BARCODE,9,1)
        """
    return DBComector.executeQuery2('KV',sql,parm)


def pdadata(sdate,beh):    
    sql = f""" 
    select itf02,itf04,left(a.barcode,8) PN,ima02,right(a.barcode,2) packagecode,count(a.barcode) pics,docno
    ,right(convert(varchar(16),CR_DATE,121),11) updtime
	,lotno=d.DEREMARK,updname=firstName
	from ITFILE_D a with(nolock)
	inner join (	select distinct barcode
	,DEREMARK=case when DEREMARK is null then CONVERT(VARCHAR(10),sm_date, 12) + case when SUBSTRING(c.barcode,9,1)='I' then 'BC' when SUBSTRING(c.barcode,9,1)='N' then 'B' when SUBSTRING(c.barcode,9,1)='D' then 'TF' when SUBSTRING(c.barcode,9,1)='G' then 'C' when SUBSTRING(c.barcode,9,1)='F' then 'FS' else 'NN' end else DEREMARK  end 
	from  smbarcode01 c with (nolock) where getdate >getdate()-60
    and beh_no in ({beh})
	) d on a.barcode=d.barcode
    left join ima_file b with(nolock) on b.ima01=left(a.barcode,8)
	left join SC_USER e with (nolock) on account= itf03
    where CR_DATE >='{sdate} 00:00:00' and CR_DATE <='{sdate} 23:59:50' 
    and IS_DEL =0
    group by docno,itf02,itf04,left(a.barcode,8),ima02,right(a.barcode,2),convert(varchar(16),CR_DATE,121)
	,d.DEREMARK,firstName
    order by convert(varchar(16),CR_DATE,121) desc  
    """
    return DBComector.executeQuery('KV', sql)
    
def PickLabel(OGA01):    
    sql = f""" 
    
    select itf02,itf04,a.Barcode,beh_no=c.FA_sname,lotno=b.DEREMARK
	from ITFILE_D a with(nolock)
	left join smbarcode01 b with(nolock) on a.barcode=b.barcode
	left join SMfactor  c with(nolock) on c.barcode_en=b.beh_no
    where a.itf02 ='{OGA01}' or a.itf04 ='{OGA01}'
    and b.IM_SANO1 is null
    order by a.barcode
    
    """
    return DBComector.executeQuery('KV', sql)

def PickOGB(OGA01):    
    if OGA01[1]=="M":
        sql = f""" 
        select ogb01,ogb03,ogb31,ogb32,ogb04,ogb06
        ,OGB09,OGB091,case when ogb17='N' then OGB092 else OGG092 end as OGB092
        ,case when ogb17='N' then OGB910 else OGG10 end as OGB910
        ,case when ogb17='N' then OGB912 else OGG12 end as OGB912
        ,case when ogb17='N' then OGBUD02 else TA_OGG05 end as OGBUD02,
        case when ogb17='N' then OGBUD08 else ta_ogg01 end as OGBUD08 from KV.OGB_FILE
        LEFT JOIN KV.ogg_file ON ogg01=ogb01 AND ogg03=ogb03 
        where ogb01 in ( select imnud06 from KV.imn_file where imn01='{OGA01}' )
        and ogb04 not like 'M%'
        order by ogb01,ogb03
        """
    else:
        sql = f""" 
        select ogb01,ogb03,ogb31,ogb32,ogb04,ogb06,OGB09,OGB091,case when ogb17='N' then OGB092 else OGG092 end as OGB092
        ,case when ogb17='N' then OGB910 else OGG10 end as OGB910
        ,case when ogb17='N' then OGB912 else OGG12 end as OGB912
        ,case when ogb17='N' then OGBUD02 else TA_OGG05 end as OGBUD02,
        case when ogb17='N' then OGBUD08 else ta_ogg01 end as OGBUD08  from KV.OGB_FILE
        LEFT JOIN KV.ogg_file ON ogg01=ogb01 AND ogg03=ogb03 
        where ogb01 ='{OGA01}' 
        and ogb04 not like 'M%'
        order by ogb01,ogb03
        """
    logging.info(sql)
    return DBComector.executeQuery('tiptop-kv', sql)
    
def pdadata01(sdate):    
    sql = f""" 
    
    select itf02,itf04,left(a.barcode,8) PN,ima02,right(a.barcode,2) packagecode,count(a.barcode) pics,docno
    ,right(convert(varchar(16),CR_DATE,121),11) updtime
	,lotno=d.DEREMARK,updname=firstName
	from ITFILE_D a with(nolock)
    left join ima_file b with(nolock) on b.ima01=left(barcode,8)
	left join SC_USER e with (nolock) on account= itf03
	left join (	select distinct barcode
	,DEREMARK=case when DEREMARK is null then CONVERT(VARCHAR(10),sm_date, 12) + case when SUBSTRING(c.barcode,9,1)='I' then 'BC' when SUBSTRING(c.barcode,9,1)='N' then 'B' when SUBSTRING(c.barcode,9,1)='D' then 'TF' when SUBSTRING(c.barcode,9,1)='G' then 'C' when SUBSTRING(c.barcode,9,1)='F' then 'FS' else 'NN' end else DEREMARK  end 
	from  smbarcode01 c with (nolock) where getdate >getdate()-220
	) d on a.barcode=d.barcode
    where CR_DATE >='{sdate} 00:00:00' and CR_DATE <='{sdate} 23:59:50' 
    and IS_DEL =0
    group by docno,itf02,itf04,left(a.barcode,8),ima02,right(a.barcode,2),convert(varchar(16),CR_DATE,121)
	,d.DEREMARK,firstName
    order by convert(varchar(16),CR_DATE,121) desc  
    """
    return DBComector.executeQuery('KV', sql)

def imsatemp(parm):
    sql = """
        insert into imsatemp 
        (sm_no,docno,pr_no,pr_name,pr_pack,pr_weight,pr_water,pr_okw,pr_packun,pr_priceun,stock_no,heirship,saout_no,lotship,oga02,sysdate) 
        values(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,GETDATE()) 
    """
    DBComector.executeSQL2('KV', sql,parm)
    #DBComector.executeSQL('KV', sql, parm)

def imsatemp1Del(form,form1):
    parm = [form,form1]
    sql = """
        delete from imsatemp1 where Saout_no=? and imnud06 = ?
    """
    DBComector.executeSQL('KV', sql, parm)

def imsatemp1(parm):
    sql = """
        insert into imsatemp1 
        (sm_no,docno,pr_no,pr_name,pr_pack,pr_weight,pr_water,pr_okw,pr_packun,pr_priceun,stock_no,heirship,saout_no,lotship,imnud06,oga02,sysdate) 
        values(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,GETDATE()) 
    """
    DBComector.executeSQL2('KV', sql,parm)

def ToDoList1(form):
    parm = [form]
    sql = """
        select imsatemp.* from imsatemp where 1= 1
        and saout_no = ?
        order by pr_no
    """
    return DBComector.executeQuery('KV',sql,parm)

def ToDoList_s(OGB01):
    add = {'P1': OGB01}
    sql = """
        select * FROM(
            select * FROM(
                select OGB01,OGB03,OGB04,IMA02,OGB09,OGB091,OGB092,OGB910,OGB912,OGBUD02,OGBUD08,'T' as flg from OGB_FILE
                LEFT JOIN IMA_FILE on IMA01 = OGB04
                where
                ogb17 = 'N'
                Union All
                select OGB01,OGB03,OGB04,IMA02,OGG09,OGG091,OGG092,OGG10,OGG12,TA_OGG05,ta_ogg01,'T' as flg from OGB_FILE
                LEFT JOIN ogg_file ON ogg01=ogb01 AND ogg03=ogb03 AND ogg20='1'
                LEFT JOIN IMA_FILE on IMA01 = OGB04
                where
                ogb17 = 'Y'
            ) aa
            where
            aa.OGB01 = :P1
            and substr(aa.OGB04,1,1) <> 'M'
            Union All
            select IMN01,IMN02,IMN03,IMA02,IMN04,IMN05,IMN06,IMN30,IMN32,IMNUD05,IMNUD10,'T' as flg from IMN_FILE
            LEFT JOIN IMA_FILE ON IMA01 = IMN03
            where
            IMN01 = :P1
            and substr(IMN03,1,1) <> 'M'
        ) Q
		ORDER BY Q.OGB01,OGB04,Q.OGB092,OGBUD02
    """
    return DBComector.executeQuery('tiptop-kv', sql, add)

def get_SM_warehouse(en,form):
    sql = f"""
        select * from (
        select ITFA.BARCODE,SMA.IM_SANO1 from ITFILE_D ITFA
        LEFT JOIN SMbarcode01 SMA on SMA.BARCODE = ITFA.BARCODE and ITFA.IM_SANO1 = SMA.IM_SANO1
        LEFT JOIN ITFILE_M ITF_M on ITFA.ISEQ = ITF_M.ISEQ
        where
        ITFA.IM_SANO1 = '{form}'
        and ITF_M.FACTORY_NO = '{en}'
        ) Q
        where
        Q.IM_SANO1 is null
    """
    return DBComector.executeQuery('KV', sql)

def countBarcode(form):
    sql = f"""
        select count(BARCODE) countBarcode from SMbarcode01
        where
        IM_SANO1 = '{form}'
    """
    return DBComector.executeQuery('KV', sql)

def up_warehouse(form,en,log):
    sql = f"""
        UPDATE smbarcode01 SET IM_SANO1 = '{form}',im_sadate = GETDATE(),SMB01 = '{log}',IM_SAdate2 = GETDATE()
        where
        beh_no = '{en}'
        and isnull(IM_SANO1,'') = ''
        and BARCODE in (
        select BARCODE from ITFILE_D ITFA
        LEFT JOIN ITFILE_M ITF_M on ITFA.ISEQ = ITF_M.ISEQ
        where
        IM_SANO1 = '{form}'
        and ITF_M.FACTORY_NO = '{en}')
    """
    DBComector.executeSQL('KV', sql)
    
def up_warehouseIN(form,en,log):
    sql = f"""
        UPDATE smbarcode01 SET IM_SANO1 = '{form}',im_sadate = GETDATE(),SMB01 = '{log}',IM_SAdate2 = GETDATE()
        where
        beh_no in  ('I','N')
        and isnull(IM_SANO1,'')=''
        and BARCODE in (
        select BARCODE from ITFILE_D ITFA
        LEFT JOIN ITFILE_M ITF_M on ITFA.ISEQ = ITF_M.ISEQ
        where
        IM_SANO1 = '{form}'
        and ITF_M.FACTORY_NO = '{en}')
    """
    DBComector.executeSQL('KV', sql)