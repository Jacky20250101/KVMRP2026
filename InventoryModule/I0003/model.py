from model import base
from DBConnect import DBComector

def imsatempDel(form,site):
    parm = [site,form]
    sql = """
        delete from imsatemp where sm_no=? and Saout_no=?
    """
    DBComector.executeSQL('KV', sql, parm)

def ToGroupList(form, site):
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

def imsatemp(parm):
    sql = """
        insert into imsatemp 
        (sm_no,docno,pr_no,pr_name,pr_pack,pr_weight,pr_water,pr_okw,pr_packun,pr_priceun,stock_no,heirship,saout_no,lotship,oga02,sysdate) 
        values(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,GETDATE()) 
    """
    DBComector.executeSQL('KV', sql, parm)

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
    DBComector.executeSQL('KV', sql, parm)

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
        and IM_SANO1 is null
        and BARCODE in (
        select BARCODE from ITFILE_D ITFA
        LEFT JOIN ITFILE_M ITF_M on ITFA.ISEQ = ITF_M.ISEQ
        where
        IM_SANO1 = '{form}'
        and ITF_M.FACTORY_NO = '{en}')
    """
    DBComector.executeSQL('KV', sql)